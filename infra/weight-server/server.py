import hashlib
import json
import os
import subprocess
import tempfile
import threading
from pathlib import Path

import httpx
import torch
from fastapi import FastAPI, Header, HTTPException
from huggingface_hub import snapshot_download
from safetensors.torch import load_file, save_file
from huggingface_hub import HfApi, hf_hub_download

hf_api = HfApi()

app = FastAPI(title="WeightStream Server")

HF_CACHE = Path(os.getenv("HF_CACHE_DIR", "/weights_cache/hf"))
GGUF_CACHE = Path(os.getenv("GGUF_CACHE_DIR", "/weights_cache/gguf"))
HOST_GGUF_DIR = os.getenv("HOST_GGUF_DIR", "/tmp/custom_weights/gguf")

HF_CACHE.mkdir(parents=True, exist_ok=True)
GGUF_CACHE.mkdir(parents=True, exist_ok=True)

_BUILD_LOCKS: dict[str, threading.Lock] = {}
_LOCKS_GUARD = threading.Lock()
MOUNTED_TAGS: dict[str, dict] = {}

ALLOWED_OUTTYPES = {"f16", "bf16", "q8_0", "f32"}

ADAPTER_REGISTRY = {
    "qwen25-coder-selfplay": {
        "hf_repo": "byjonny/Qwen2.5-Coder-3B-SelfPlay-LoRA",
        "base_hf_id": "Qwen/Qwen2.5-Coder-3B-Instruct",
    },
    "qwen25-coder-reason": {
        "hf_repo": "moos124/qwen-2.5-coder-3b-lora-reasoning",
        "base_hf_id": "Qwen/Qwen2.5-Coder-3B-Instruct",
    },
    "qwen25-legal": {
        "hf_repo": "dellaneirasyfd/qwen2.5-3b-legal-lora",
        "base_hf_id": "Qwen/Qwen2.5-3B-Instruct",
    },
}

_TRANSCODE_SEMAPHORE = threading.Semaphore(1)

def _get_lock(key: str) -> threading.Lock:
    with _LOCKS_GUARD:
        if key not in _BUILD_LOCKS:
            _BUILD_LOCKS[key] = threading.Lock()
        return _BUILD_LOCKS[key]

@app.post("/v1/weights/mount-repo")
def mount_hf_repo_to_ollama(
    repo_id: str,
    x_ollama_url: str = Header(...),
    x_base_model: str = Header(...),
    x_target_rank: int = Header(default=8),
    x_outtype: str = Header(default="q8_0"),
    x_max_mb: float = Header(default=100.0),
):
    """Dynamically verifies, downloads, QR-SVD compresses, and mounts any HF PEFT LoRA repo."""
    outtype = x_outtype.lower().strip()
    if outtype not in ALLOWED_OUTTYPES:
        raise HTTPException(400, f"Invalid X-Outtype '{outtype}'. Allowed: {sorted(ALLOWED_OUTTYPES)}")

    mount_key = f"{x_ollama_url}|{x_base_model}|repo:{repo_id}|{x_target_rank}|{outtype}"
    if mount_key in MOUNTED_TAGS:
        return MOUNTED_TAGS[mount_key]

    with _get_lock(mount_key):
        if mount_key in MOUNTED_TAGS:
            return MOUNTED_TAGS[mount_key]

        # 1. Pre-flight size & PEFT check before downloading weights
        try:
            info = hf_api.model_info(repo_id, files_metadata=True)
        except Exception as e:
            raise HTTPException(404, f"Repo lookup failed for {repo_id}: {e}")

        if info.gated is not False:
            raise HTTPException(403, f"Repo {repo_id} is gated or private")

        files = {s.rfilename: (s.size or 0) for s in (info.siblings or [])}
        if "adapter_model.safetensors" not in files or "adapter_config.json" not in files:
            raise HTTPException(422, f"Repo {repo_id} is not a PEFT LoRA")

        size_mb = files["adapter_model.safetensors"] / (1024 * 1024)
        if size_mb > x_max_mb:
            raise HTTPException(413, f"LoRA size {size_mb:.1f}MB exceeds X-Max-Mb={x_max_mb}MB")

        safe_slug = re.sub(r"[^a-z0-9\-]", "-", repo_id.split("/")[-1].lower())[:28].strip("-")
        cache_id = hashlib.sha256(f"{repo_id}:{x_target_rank}:{outtype}".encode()).hexdigest()[:10]
        gguf_filename = f"{safe_slug}_r{x_target_rank}_{outtype}_{cache_id}.gguf"
        container_gguf = GGUF_CACHE / gguf_filename

        if not container_gguf.exists():
            hf_dir = Path(
                snapshot_download(
                    repo_id=repo_id,
                    cache_dir=str(HF_CACHE),
                    allow_patterns=["adapter_model.safetensors", "adapter_config.json"],
                )
            )
            cfg = json.loads((hf_dir / "adapter_config.json").read_text())
            base_hf_id = cfg.get("base_model_name_or_path")
            if not base_hf_id:
                raise HTTPException(422, f"{repo_id} adapter_config.json missing base_model_name_or_path")

            with _TRANSCODE_SEMAPHORE:
                with tempfile.TemporaryDirectory() as tmp:
                    tmp_path = Path(tmp)
                    compress_lora_svd(hf_dir, tmp_path, x_target_rank)
                    subprocess.run(
                        [
                            "python3",
                            "/opt/llama.cpp/convert_lora_to_gguf.py",
                            str(tmp_path),
                            "--base-model-id",
                            base_hf_id,
                            "--outfile",
                            str(container_gguf),
                            "--outtype",
                            outtype,
                        ],
                        check=True,
                    )

        gguf_bytes = container_gguf.read_bytes()
        digest_str = f"sha256:{hashlib.sha256(gguf_bytes).hexdigest()}"
        httpx.post(f"{x_ollama_url}/api/blobs/{digest_str}", content=gguf_bytes, timeout=180.0).raise_for_status()

        derived_tag = f"{x_base_model.split(':')[0]}-wtp-{safe_slug}-r{x_target_rank}-{outtype}"
        resp = httpx.post(
            f"{x_ollama_url}/api/create",
            json={
                "model": derived_tag,
                "from": x_base_model,
                "adapters": {gguf_filename: digest_str},
                "stream": False,
            },
            timeout=180.0,
        )
        resp.raise_for_status()

        result = {"model_tag": derived_tag, "repo_id": repo_id, "rank": x_target_rank, "outtype": outtype}
        MOUNTED_TAGS[mount_key] = result
        return result

@app.get("/v1/weights/search")
def search_loras(
    q: str,
    base_model: str = "Qwen/Qwen2.5-Coder-3B-Instruct",
    max_mb: float = 100.0,
    limit: int = 10,
):
    """Searches HuggingFace for verified, ungated, small PEFT LoRAs matching a base model."""
    candidates = hf_api.list_models(
        search=q,
        filter=["peft"],
        sort="downloads",
        limit=limit * 4,  # Over-fetch to account for filtered-out repos
    )

    results = []
    base_short = base_model.split("/")[-1].lower()

    for m in candidates:
        if len(results) >= limit:
            break
        try:
            info = hf_api.model_info(m.id, files_metadata=True)
            if info.gated is not False:
                continue

            files = {s.rfilename: (s.size or 0) for s in (info.siblings or [])}
            if "adapter_model.safetensors" not in files or "adapter_config.json" not in files:
                continue

            size_mb = round(files["adapter_model.safetensors"] / (1024 * 1024), 2)
            if size_mb <= 0 or size_mb > max_mb:
                continue

            # Fetch tiny ~500B config to verify exact base architecture & native rank
            cfg_path = hf_hub_download(repo_id=m.id, filename="adapter_config.json", cache_dir=str(HF_CACHE))
            cfg = json.loads(Path(cfg_path).read_text())
            declared_base = str(cfg.get("base_model_name_or_path", "")).lower()

            if base_short not in declared_base:
                continue

            results.append({
                "repo_id": m.id,
                "base_model": cfg.get("base_model_name_or_path"),
                "size_mb": size_mb,
                "native_rank": cfg.get("r"),
                "lora_alpha": cfg.get("lora_alpha"),
                "downloads": info.downloads or 0,
            })
        except Exception:
            continue

    return {"query": q, "base_model": base_model, "max_mb": max_mb, "matches": results}

def compress_lora_svd(src_dir: Path, dst_dir: Path, target_rank: int):
    st_path = src_dir / "adapter_model.safetensors"
    state_dict = load_file(str(st_path))
    new_tensors = {}

    prefixes = {k.replace(".lora_A.weight", "") for k in state_dict if ".lora_A.weight" in k}
    for prefix in prefixes:
        A = state_dict[f"{prefix}.lora_A.weight"].float()  # [r, in_dim]
        B = state_dict[f"{prefix}.lora_B.weight"].float()  # [out_dim, r]
        if target_rank < A.shape[0]:
            # Fast exact QR-SVD on tiny [r, r] core instead of full [out_dim, in_dim] matrix
            Q_B, R_B = torch.linalg.qr(B)          # Q_B: [out_dim, r], R_B: [r, r]
            Q_A, R_A = torch.linalg.qr(A.T)        # Q_A: [in_dim, r],  R_A: [r, r]
            U, S, Vh = torch.linalg.svd(R_B @ R_A.T, full_matrices=False)

            sqrt_S = torch.sqrt(S[:target_rank])
            new_B = (Q_B @ U[:, :target_rank]) * sqrt_S
            new_A = sqrt_S.unsqueeze(1) * (Vh[:target_rank, :] @ Q_A.T)
        else:
            new_A, new_B = A, B

        new_tensors[f"{prefix}.lora_A.weight"] = new_A.half().contiguous()
        new_tensors[f"{prefix}.lora_B.weight"] = new_B.half().contiguous()

    cfg = json.loads((src_dir / "adapter_config.json").read_text())
    cfg["r"] = min(target_rank, cfg.get("r", target_rank))
    (dst_dir / "adapter_config.json").write_text(json.dumps(cfg))
    save_file(new_tensors, str(dst_dir / "adapter_model.safetensors"))

@app.get("/health")
def health():
    return {"status": "ok", "mounted": list(MOUNTED_TAGS.keys())}

@app.post("/v1/weights/mount/{slug}")
def mount_adapter_to_ollama(
    slug: str,
    x_ollama_url: str = Header(...),
    x_base_model: str = Header(...),
    x_target_rank: int = Header(default=8),
    x_outtype: str = Header(default="f16"),
):
    if slug not in ADAPTER_REGISTRY:
        raise HTTPException(404, f"Unknown adapter slug: {slug}")

    outtype = x_outtype.lower().strip()
    if outtype not in ALLOWED_OUTTYPES:
        raise HTTPException(400, f"Invalid X-Outtype '{outtype}'. Allowed: {sorted(ALLOWED_OUTTYPES)}")

    mount_key = f"{x_ollama_url}|{x_base_model}|{slug}|{x_target_rank}|{outtype}"
    if mount_key in MOUNTED_TAGS:
        return MOUNTED_TAGS[mount_key]

    with _get_lock(mount_key):
        if mount_key in MOUNTED_TAGS:
            return MOUNTED_TAGS[mount_key]

        spec = ADAPTER_REGISTRY[slug]
        cache_id = hashlib.sha256(f"{slug}:{x_target_rank}:{outtype}".encode()).hexdigest()[:10]
        gguf_filename = f"{slug}_r{x_target_rank}_{outtype}_{cache_id}.gguf"
        container_gguf = GGUF_CACHE / gguf_filename
        host_gguf = f"{HOST_GGUF_DIR}/{gguf_filename}"

        if not container_gguf.exists():
            print(f"[wtp] Downloading & transcoding {slug} -> rank={x_target_rank}, outtype={outtype}...", flush=True)
            hf_dir = Path(
                snapshot_download(
                    repo_id=spec["hf_repo"],
                    cache_dir=str(HF_CACHE),
                    allow_patterns=["adapter_model.safetensors", "adapter_config.json"],
                )
            )
            with _TRANSCODE_SEMAPHORE:
                with tempfile.TemporaryDirectory() as tmp:
                    tmp_path = Path(tmp)
                    compress_lora_svd(hf_dir, tmp_path, x_target_rank)
                    subprocess.run(
                        [
                            "python3",
                            "/opt/llama.cpp/convert_lora_to_gguf.py",
                            str(tmp_path),
                            "--base-model-id",
                            spec["base_hf_id"],
                            "--outfile",
                            str(container_gguf),
                            "--outtype",
                            outtype,
                        ],
                        check=True,
                    )
            print(f"[wtp] Created {gguf_filename}", flush=True)

        gguf_bytes = container_gguf.read_bytes()
        gguf_sha256 = hashlib.sha256(gguf_bytes).hexdigest()
        digest_str = f"sha256:{gguf_sha256}"

        blob_resp = httpx.post(
            f"{x_ollama_url}/api/blobs/{digest_str}",
            content=gguf_bytes,
            timeout=180.0,
        )
        blob_resp.raise_for_status()

        derived_tag = f"{x_base_model.split(':')[0]}-wtp-{slug}-r{x_target_rank}-{outtype}"
        resp = httpx.post(
            f"{x_ollama_url}/api/create",
            json={
                "model": derived_tag,
                "from": x_base_model,
                "adapters": {gguf_filename: digest_str},
                "stream": False,
            },
            timeout=180.0,
        )
        if resp.status_code != 200:
            print(f"[wtp] Ollama /api/create error {resp.status_code}: {resp.text}", flush=True)
        resp.raise_for_status()

        result = {"model_tag": derived_tag, "rank": x_target_rank, "gguf": host_gguf}
        MOUNTED_TAGS[mount_key] = result
        print(f"[wtp] Mounted {derived_tag} on {x_ollama_url}", flush=True)
        return result
