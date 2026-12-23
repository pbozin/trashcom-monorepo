from io import BytesIO
import json
import logging
import os
import re
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
import unicodedata
import xml.etree.ElementTree as ET
import httpx

logger = logging.getLogger(__name__)

_THREAD_LOCAL = threading.local()
_ARXIV_RATE_LOCK = threading.Lock()
_CACHE_LOCK = threading.Lock()
_CACHE_DB = "/workspace/research_cache.db"
_LAST_ARXIV_CALL = 0.0

HEADERS = {"User-Agent": "TrashcomResearchBot/1.0 (mailto:bots@trashcom.local)"}

# Modular URL & Namespace components to prevent path stripping
HTTP = "http" + "://"
HTTPS = "https" + "://"

ARXIV_API_URL = f"{HTTP}export.arxiv.org/api/query"
ARXIV_PDF_BASE = f"{HTTPS}arxiv.org/pdf"
ATOM_NS = f"{HTTP}www.w3.org/2005/Atom"

OPENALEX_SEARCH_URL = f"{HTTPS}api.openalex.org/works"
OPENALEX_WORKS_BASE = f"{HTTPS}api.openalex.org/works/{HTTPS}doi.org"
S2_PAPER_BASE = f"{HTTPS}api.semanticscholar.org/graph/v1/paper/DOI"


def _get_cache_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(_CACHE_DB, timeout=10.0)
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS paper_cache (
            cache_key TEXT PRIMARY KEY,
            payload_json TEXT NOT NULL,
            created_at REAL DEFAULT (unixepoch())
        )
        """
    )
    return conn


def get_cached_research(cache_key: str) -> dict | list | str | None:
    try:
        with _CACHE_LOCK:
            with _get_cache_conn() as conn:
                row = conn.execute(
                    "SELECT payload_json FROM paper_cache WHERE cache_key = ?",
                    (cache_key.lower().strip(),),
                ).fetchone()
                return json.loads(row[0]) if row else None
    except (sqlite3.Error, json.JSONDecodeError) as e:
        logger.warning("Cache read failed for %s: %s", cache_key, e)
        return None


def set_cached_research(cache_key: str, payload: dict | list | str):
    try:
        with _CACHE_LOCK:
            with _get_cache_conn() as conn:
                conn.execute(
                    "INSERT OR REPLACE INTO paper_cache (cache_key, payload_json) VALUES (?, ?)",
                    (cache_key.lower().strip(), json.dumps(payload)),
                )
    except (sqlite3.Error, TypeError) as e:
        logger.warning("Cache write failed for %s: %s", cache_key, e)


def _get_client() -> httpx.Client:
    if not hasattr(_THREAD_LOCAL, "research_client"):
        _THREAD_LOCAL.research_client = httpx.Client(
            timeout=20.0,
            headers=HEADERS,
            follow_redirects=True,
        )
    return _THREAD_LOCAL.research_client


def _parse_openalex_abstract(inv_idx: dict | None) -> str:
    """Reconstructs plain-text abstract from OpenAlex's inverted index."""
    if not inv_idx or not isinstance(inv_idx, dict):
        return ""
    words = {}
    for word, positions in inv_idx.items():
        for pos in positions:
            words[pos] = word
    return " ".join(words[i] for i in sorted(words))


def _normalize_title(title: str) -> str:
    """Strips punctuation, case, and extra spaces for reliable title matching."""
    return re.sub(r"[^a-z0-9]+", "", (title or "").lower())


def _deduplicate_papers(papers: list[dict]) -> list[dict]:
    """Deduplicates papers by normalized title, merging missing PDF URLs or abstracts."""
    seen: dict[str, dict] = {}
    deduped: list[dict] = []

    for paper in papers:
        norm_title = _normalize_title(paper.get("title", ""))
        key = norm_title or paper.get("id", "").lower().strip()
        if not key:
            continue

        if key not in seen:
            entry = dict(paper)
            seen[key] = entry
            deduped.append(entry)
        else:
            existing = seen[key]
            if not existing.get("abstract") and paper.get("abstract"):
                existing["abstract"] = paper["abstract"]
            if not existing.get("pdf_url") and paper.get("pdf_url"):
                existing["pdf_url"] = paper["pdf_url"]
            if existing.get("source") != "DOI" and paper.get("source") == "DOI":
                existing["source"] = "DOI"
                existing["id"] = paper["id"]

    return deduped


def _download_with_pypaperbot(doi: str) -> bytes | None:
    """Uses PyPaperBot CLI in a temp directory to fetch a PDF by DOI and return its bytes."""
    if not doi:
        return None

    with tempfile.TemporaryDirectory() as tmpdir:
        cmd = [
            sys.executable,
            "-m",
            "PyPaperBot",
            f"--doi={doi}",
            f"--dwn-dir={tmpdir}",
        ]
        try:
            subprocess.run(
                cmd,
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=45,
            )
            for filename in os.listdir(tmpdir):
                if filename.lower().endswith(".pdf"):
                    with open(os.path.join(tmpdir, filename), "rb") as f:
                        return f.read()
        except (subprocess.SubprocessError, OSError) as e:
            logger.warning("PyPaperBot fallback failed for DOI %s: %s", doi, e)
            return None
    return None


def search_arxiv(query: str, max_results: int = 3) -> list[dict]:
    """Thread-safe arXiv API search with SQLite caching and graceful error handling."""
    clean_q = query.strip()
    if not clean_q:
        return []

    cache_key = f"arxiv:{max_results}:{clean_q.lower()}"
    cached = get_cached_research(cache_key)
    if isinstance(cached, list):
        return cached

    global _LAST_ARXIV_CALL
    with _ARXIV_RATE_LOCK:
        elapsed = time.time() - _LAST_ARXIV_CALL
        if elapsed < 3.0:
            time.sleep(3.0 - elapsed)
        _LAST_ARXIV_CALL = time.time()

    try:
        client = _get_client()
        r = client.get(
            ARXIV_API_URL,
            params={"search_query": f"all:{clean_q}", "start": 0, "max_results": max_results},
        )
        r.raise_for_status()

        ns = {"atom": ATOM_NS}
        root = ET.fromstring(r.text)
        papers = []
        for entry in root.findall("atom:entry", ns):
            raw_id = entry.findtext("atom:id", default="", namespaces=ns)
            arxiv_id = raw_id.rsplit("/abs/", 1)[-1]
            title = re.sub(r"\s+", " ", entry.findtext("atom:title", default="", namespaces=ns)).strip()
            summary = re.sub(r"\s+", " ", entry.findtext("atom:summary", default="", namespaces=ns)).strip()
            if title:
                papers.append({
                    "source": "arXiv",
                    "id": arxiv_id,
                    "title": title,
                    "abstract": summary,
                    "pdf_url": f"{ARXIV_PDF_BASE}/{arxiv_id}.pdf" if arxiv_id else "",
                })

        if papers:
            set_cached_research(cache_key, papers)
        return papers
    except (httpx.HTTPError, ET.ParseError) as e:
        logger.warning("arXiv search failed for '%s': %s", clean_q, e)
        return []


def search_openalex(query: str, max_results: int = 3) -> list[dict]:
    """Searches OpenAlex by title or keywords with graceful error handling."""
    clean_q = query.strip()
    if not clean_q:
        return []

    cache_key = f"oa_search:{max_results}:{clean_q.lower()}"
    cached = get_cached_research(cache_key)
    if isinstance(cached, list):
        return cached

    try:
        client = _get_client()
        r = client.get(
            OPENALEX_SEARCH_URL,
            params={"search": clean_q, "per-page": max_results},
        )
        r.raise_for_status()
        results = r.json().get("results", [])

        papers = []
        for item in results:
            raw_doi = item.get("doi") or ""
            clean_doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", raw_doi).strip()
            best_oa = item.get("best_oa_location") or {}
            pdf_url = best_oa.get("pdf_url") or ""

            papers.append({
                "source": "DOI" if clean_doi else "OpenAlex",
                "id": clean_doi or item.get("id", ""),
                "title": item.get("title") or "Untitled",
                "abstract": _parse_openalex_abstract(item.get("abstract_inverted_index")),
                "pdf_url": pdf_url,
            })

        if papers:
            set_cached_research(cache_key, papers)
        return papers
    except (httpx.HTTPError, ValueError, KeyError) as e:
        logger.warning("OpenAlex search failed for '%s': %s", clean_q, e)
        return []

def fetch_by_doi(doi: str) -> dict | None:
    """Resolves a DOI via cache, OpenAlex, and Semantic Scholar with per-source error isolation."""
    clean_doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi.strip()).strip()
    if not clean_doi:
        return None

    cache_key = f"doi_meta:{clean_doi}"
    cached = get_cached_research(cache_key)
    if isinstance(cached, dict):
        return cached

    client = _get_client()
    title, abstract, pdf_url = "", "", ""

    # 1. OpenAlex
    try:
        oa_resp = client.get(f"{OPENALEX_WORKS_BASE}/{clean_doi}")
        if oa_resp.status_code == 200:
            data = oa_resp.json()
            title = data.get("title") or ""
            best_oa = data.get("best_oa_location") or {}
            pdf_url = best_oa.get("pdf_url") or ""
            abstract = _parse_openalex_abstract(data.get("abstract_inverted_index"))
    except (httpx.HTTPError, ValueError) as e:
        logger.warning("OpenAlex DOI lookup failed for %s: %s", clean_doi, e)

    # 2. Fallback to Semantic Scholar if abstract or OA PDF is missing
    if not abstract or not pdf_url:
        try:
            s2_resp = client.get(
                f"{S2_PAPER_BASE}:{clean_doi}",
                params={"fields": "title,abstract,openAccessPdf"},
            )
            if s2_resp.status_code == 200:
                s2 = s2_resp.json()
                title = title or s2.get("title") or ""
                abstract = abstract or s2.get("abstract") or ""
                pdf_url = pdf_url or (s2.get("openAccessPdf") or {}).get("url") or ""
        except (httpx.HTTPError, ValueError) as e:
            logger.warning("Semantic Scholar DOI lookup failed for %s: %s", clean_doi, e)

    if not title and not abstract:
        return None

    result = {
        "source": "DOI",
        "id": clean_doi,
        "title": title,
        "abstract": abstract,
        "pdf_url": pdf_url,
    }
    set_cached_research(cache_key, result)
    return result


def extract_oa_pdf_text(
    pdf_url: str, doi: str = "", max_chars: int = 8000
) -> str:
    """Extracts text from cache or OA PDF URL, falling back to PyPaperBot via DOI."""
    clean_doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi.strip()).strip()
    identifier = clean_doi or pdf_url.strip()
    if not identifier:
        return ""

    cache_key = f"pdf_text:{max_chars}:{identifier}"
    cached = get_cached_research(cache_key)
    if isinstance(cached, str):
        return cached

    try:
        from pypdf import PdfReader
    except ImportError:
        logger.warning("pypdf not installed; skipping PDF text extraction.")
        return ""

    pdf_bytes = None

    # 1. Try direct open-access URL first
    if pdf_url:
        try:
            client = _get_client()
            r = client.get(pdf_url, timeout=25.0)
            if (
                r.status_code == 200
                and "pdf" in r.headers.get("content-type", "").lower()
            ):
                pdf_bytes = r.content
        except httpx.HTTPError as e:
            logger.warning("Direct PDF download failed for %s: %s", pdf_url, e)

    # 2. Fallback to PyPaperBot using the DOI if direct URL failed or wasn't found
    if not pdf_bytes and clean_doi:
        pdf_bytes = _download_with_pypaperbot(clean_doi)

    if not pdf_bytes:
        return ""

    # 3. Parse PDF safely (handles corrupted or encrypted PDFs)
    try:
        reader = PdfReader(BytesIO(pdf_bytes))
        chunks = []
        total = 0
        for page in reader.pages[:8]:
            txt = (page.extract_text() or "").strip()
            if txt:
                chunks.append(txt)
                total += len(txt)
                if total >= max_chars:
                    break
        raw_text = unicodedata.normalize("NFKC", "\n\n".join(chunks))
        extracted_text = re.sub(r"([a-zA-Z])-\s*\n\s*([a-zA-Z])", r"\1\2", raw_text)[:max_chars]
        if extracted_text:
            set_cached_research(cache_key, extracted_text)
        return extracted_text

    except Exception as e:
        logger.warning("Failed to parse PDF for %s: %s", identifier, e)
        return ""


def gather_research(
    query: str = "", doi: str = "", max_chars: int = 6000
) -> tuple[list[dict], str]:
  """
    Unified research entry point: resolves a DOI or searches OpenAlex + arXiv,
    deduplicates/ranks hits, and extracts full text for the top paper.
    """
  papers = []

  if doi:
    clean_doi = doi.strip().rstrip(".,;:)")
    paper = fetch_by_doi(clean_doi)
    papers.append(
        paper
        or {
            "source": "DOI",
            "id": clean_doi,
            "title": clean_doi,
            "abstract": "",
            "pdf_url": "",
        }
    )
  elif query:
    oa_papers = search_openalex(query, max_results=3)
    arxiv_papers = search_arxiv(query, max_results=3)
    papers = _deduplicate_papers(oa_papers + arxiv_papers)

  if not papers:
    return [], ""

  # Prioritize papers with a direct OA PDF or DOI so full-text extraction succeeds
  papers.sort(
      key=lambda p: (bool(p.get("pdf_url")), p.get("source") == "DOI"),
      reverse=True,
  )

  top = papers[0]
  top_doi = top["id"] if top.get("source") == "DOI" else ""
  full_text = extract_oa_pdf_text(
      pdf_url=top.get("pdf_url", ""),
      doi=top_doi,
      max_chars=max_chars,
  )

  # Drop empty stub if metadata APIs missed AND PyPaperBot found nothing
  if not top.get("abstract") and not full_text and len(papers) == 1:
    return [], ""

  return papers, full_text


def save_research_brief(topic: str, brief: str, sources: str):
    """Persists GPU-generated engineering briefs in SQLite for future sprint tickets."""
    entries = get_cached_research("briefs_index")
    if not isinstance(entries, list):
        entries = []
    entries.append({"topic": topic, "brief": brief, "sources": sources, "ts": time.time()})
    set_cached_research("briefs_index", entries[-15:])


def find_research_brief(project_slug: str, pitch: str, max_age_sec: int = 86400) -> dict | None:
    """Returns the latest saved research brief whose keywords overlap with the sprint slug/pitch."""
    entries = get_cached_research("briefs_index")
    if not isinstance(entries, list):
        return None
    target = {w.rstrip("s") for w in re.findall(r"[a-z0-9]{4,}", f"{project_slug} {pitch}".lower())}
    now = time.time()
    for entry in reversed(entries):
        if now - entry.get("ts", 0) > max_age_sec:
            continue
        q_words = {w.rstrip("s") for w in re.findall(r"[a-z0-9]{4,}", entry.get("topic", "").lower())}
        if target & q_words:
            return entry
    return None


def get_cached_papers_summary(limit: int = 20) -> str:
    """Lists downloaded/cached papers from SQLite for DM inspection."""
    try:
        with _CACHE_LOCK:
            with _get_cache_conn() as conn:
                rows = conn.execute(
                    "SELECT cache_key, payload_json, datetime(created_at, 'unixepoch') "
                    "FROM paper_cache ORDER BY created_at DESC LIMIT 100"
                ).fetchall()
    except sqlite3.Error as e:
        logger.warning("Failed to read cached papers summary: %s", e)
        return ""

    downloaded_ids: set[str] = set()
    papers_by_id: dict[str, dict] = {}

    for key, raw_json, ts in rows:
        try:
            data = json.loads(raw_json)
        except json.JSONDecodeError:
            continue

        if key.startswith("pdf_text:"):
            ident = key.split(":", 2)[-1]
            downloaded_ids.add(ident)
            papers_by_id.setdefault(ident, {"id": ident, "title": ident, "source": "PDF", "ts": ts})
        elif key.startswith("doi_meta:") and isinstance(data, dict):
            pid = data.get("id") or key.split(":", 1)[-1]
            papers_by_id[pid] = {**data, "id": pid, "ts": ts}
        elif key.startswith(("arxiv:", "oa_search:")) and isinstance(data, list):
            for p in data:
                pid = p.get("id") or p.get("pdf_url") or p.get("title")
                if pid and pid not in papers_by_id:
                    papers_by_id[pid] = {**p, "id": pid, "ts": ts}

    if not papers_by_id:
        return "Downloaded/Cached Papers: None yet."

    lines = ["Cached & Downloaded Research Papers (newest first):"]
    for pid, p in list(papers_by_id.items())[:limit]:
        has_pdf = pid in downloaded_ids or (p.get("pdf_url") in downloaded_ids)
        tag = "[FULL TEXT DOWNLOADED]" if has_pdf else "[METADATA ONLY]"
        lines.append(f"- {tag} {p.get('title', 'Untitled')} ({p.get('source', '')}: {pid}) — {p.get('ts', '')}")
    return "\n".join(lines)

