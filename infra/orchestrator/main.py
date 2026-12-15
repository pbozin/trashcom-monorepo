import os
import re
import time
import subprocess
import httpx
import json

from github import Github, Auth
from dotenv import load_dotenv
import traceback
import yaml

load_dotenv()

OLLAMA_URL = os.getenv("OLLAMA_BASE_URL")
MODEL = os.getenv("VRAM_MODEL", "qwen2.5-coder-24k:3b")

CODER_OLLAMA_URL = os.getenv("CODER_OLLAMA_URL", OLLAMA_URL)
CODER_MODEL = os.getenv("CODER_MODEL", MODEL)

MM_URL = os.getenv("MATTERMOST_URL")
MM_TEAM = os.getenv("MM_TEAM_NAME")
MM_CHANNEL = os.getenv("MM_CHANNEL_NAME")
BOT_TOKENS = {
    "adam": os.getenv("MM_ADMIN_TOKEN"),
    "dave": os.getenv("MM_DEV_TOKEN"),
    "trus": os.getenv("MM_TESTER_TOKEN"),
}

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GITHUB_REPO = os.getenv("GITHUB_REPO")
REPO_DIR = os.getenv("REPO_DIR")

with open("/app/infra/bots.yaml") as f:
    BOT_CONFIGS = yaml.safe_load(f)["bots"]

with open("/app/infra/bot_tokens.json") as f:
    STATE = json.load(f)

VIKUNJA_URL = os.getenv("VIKUNJA_URL")
VIKUNJA_TOKEN = STATE["vikunja"]["token"]
VIKUNJA_PROJECT_ID = STATE["vikunja"]["project_id"]

BOT_TOKENS = STATE["tokens"]
CHANNELS = STATE["channels"]

PERSONAS = {name: cfg["system_prompt"].strip() for name, cfg in BOT_CONFIGS.items()}

def get_bot_by_role(role: str) -> str:
    """Finds whichever bot username holds 'admin', 'developer', or 'tester'."""
    return next(name for name, cfg in BOT_CONFIGS.items() if cfg.get("role") == role)

def pick_responder(text: str) -> str:
    """Routes by explicit @mention first, then by matching bot skills, else falls back to admin."""
    lower = text.lower()
    for name in BOT_CONFIGS:
        if f"@{name}" in lower:
            return name
    for name, cfg in BOT_CONFIGS.items():
        if any(skill in lower for skill in cfg.get("skills", [])):
            return name
    return get_bot_by_role("admin")

shared_history = []
dm_histories = {"adam": [], "dave": [], "trus": []}

def add_history(speaker: str, text: str):
    shared_history.append(f"[{speaker}]: {text}")
    if len(shared_history) > 25:
        shared_history.pop(0)

def add_dm_history(bot_name: str, speaker: str, text: str):
    dm_histories[bot_name].append(f"[{speaker}]: {text}")
    if len(dm_histories[bot_name]) > 15:
        dm_histories[bot_name].pop(0)

# --- LIVE STUDIO CONTEXT (SO BOTS KNOW REAL TICKETS & GIT STATE) ---
def get_live_studio_context() -> str:
    lines = []
    try:
        # /api/v1/tasks/all reliably returns every task with accurate 'done' boolean
        r = httpx.get(
            f"{VIKUNJA_URL}/api/v1/tasks",
            headers=vk_headers(),
            timeout=5.0,
        )
        if r.status_code == 200:
            all_tasks = r.json() or []
            tasks = [t for t in all_tasks if t.get("project_id") == VIKUNJA_PROJECT_ID]
            if tasks:
                open_tasks = [t for t in tasks if not t.get("done")]
                done_tasks = [t for t in tasks if t.get("done")]
                lines.append(f"Vikunja Board Summary: {len(open_tasks)} OPEN, {len(done_tasks)} DONE.")
                for t in tasks[-8:]:
                    status = "DONE (Closed)" if t.get("done") else "OPEN (In Progress)"
                    lines.append(f"- Ticket #{t['id']}: {t['title']} -> STATUS: {status}")
            else:
                lines.append("Vikunja Board: 0 tickets exist.")
        else:
            lines.append(f"Vikunja API returned HTTP {r.status_code}")
    except Exception as e:
        lines.append(f"Vikunja lookup error: {e}")

    if os.path.exists(f"{REPO_DIR}/.git"):
        try:
            branch = subprocess.check_output(["git", "branch", "--show-current"], cwd=REPO_DIR, text=True).strip()
            last_commit = subprocess.check_output(["git", "log", "-1", "--oneline"], cwd=REPO_DIR, text=True).strip()
            lines.append(f"Git Repo ({GITHUB_REPO}): current branch `{branch}`, latest commit `{last_commit}`")
        except Exception:
            pass
    return "\n".join(lines)

def open_bot_to_bot_dm(sender: str, recipient: str, bot_map: dict) -> str:
    """Creates/fetches a real Mattermost Direct Message channel between two bots."""
    r = httpx.post(
        f"{MM_URL}/api/v4/channels/direct",
        headers=mm_headers(sender),
        json=[bot_map[sender], bot_map[recipient]],
    )
    r.raise_for_status()
    return r.json()["id"]

def get_pr_feedback(repo, pr_number: int) -> str:
    """Fetches actual GitHub review bodies, issue comments, and inline line-level comments for a PR."""
    pr = repo.get_pull(pr_number)
    reviews = [f"Review ({r.state}) by {r.user.login}: {r.body}" for r in pr.get_reviews() if r.body]
    comments = [f"Comment by {c.user.login}: {c.body}" for c in pr.get_issue_comments()]
    review_comments = [
        f"Inline comment on {c.path}:{c.original_line or c.line}: {c.body}"
        for c in pr.get_review_comments()
    ]
    all_notes = reviews + comments + review_comments
    return "\n".join(all_notes) if all_notes else "No written review comments found on GitHub yet."

def infer_project_dir_from_pr(pr) -> str:
    """Finds the projects/<slug>/ folder touched by the PR."""
    for f in pr.get_files():
        parts = f.filename.split("/")
        if len(parts) >= 2 and parts[0] == "projects":
            return f"projects/{parts[1]}"
    return "projects/passgen-ng"

def resolve_pr_from_review(channel_id: str, pr_number: int):
    """Reads Founder's GitHub PR review, directs @dave (14B) to fix, re-runs @trus pytest, and merges."""
    gh = Github(auth=Auth.Token(GITHUB_TOKEN))
    repo = gh.get_repo(GITHUB_REPO)
    pr = repo.get_pull(pr_number)

    if pr.state != "open":
        post_chat("adam", channel_id, f"PR #{pr_number} is already `{pr.state}`—nothing to fix!")
        return

    feedback = get_pr_feedback(repo, pr_number)
    branch_name = pr.head.ref
    project_rel_dir = infer_project_dir_from_pr(pr)
    project_abs_dir = os.path.join(REPO_DIR, project_rel_dir)

    # 1. @adam reads the Founder's exact GitHub review and briefs @dave
    post_chat(
        "adam",
        channel_id,
        ask_bot(
            "adam",
            f"You just read the Founder's GitHub review on PR #{pr_number} (`{branch_name}`):\n{feedback}\n\n"
            f"Summarize the Founder's feedback in 1-2 sentences and tag @dave to push the fix now.",
        ),
    )

    # 2. Check out the open PR branch cleanly
    sync_monorepo()
    run_git(["fetch", "origin", branch_name])
    run_git(["checkout", "-B", branch_name, f"origin/{branch_name}"])

    # 3. @dave applies the Founder's GitHub review using the 14B coder model
    current_code = read_project_files(project_abs_dir)
    fix_prompt = (
        f"The Founder left the following code review on GitHub PR #{pr_number}:\n{feedback}\n\n"
        f"Current files in `{project_rel_dir}/`:\n{current_code}\n\n"
        f"Apply all requested changes, ensure unit tests do not hardcode random/time outputs, "
        f"and return ONLY a valid JSON object mapping filenames to complete updated file contents."
    )
    fixed_files = extract_json(ask_bot("dave", fix_prompt, use_coder=True))
    write_project_files(project_abs_dir, fixed_files, project_rel_dir)

    run_git(["add", project_rel_dir])
    status = subprocess.check_output(["git", "status", "--porcelain"], cwd=REPO_DIR, text=True).strip()
    if not status:
        # 14B returned identical code—nudge it explicitly to change the file
        retry_prompt = (
            f"You returned identical files with zero changes. You MUST modify `test_main.py` in `{project_rel_dir}/` "
            f"to address: {feedback}\nReturn ONLY the updated JSON object mapping filenames to file contents."
        )
        fixed_files = extract_json(ask_bot("dave", retry_prompt, use_coder=True))
        write_project_files(project_abs_dir, fixed_files, project_rel_dir)
        run_git(["add", project_rel_dir])
        status = subprocess.check_output(["git", "status", "--porcelain"], cwd=REPO_DIR, text=True).strip()

    if status:
        run_git(["commit", "-m", f"fix: address founder review on PR #{pr_number}"])
        run_git(["push", "origin", branch_name])

    post_chat(
        "dave",
        channel_id,
        ask_bot(
            "dave",
            f"Tell @trus you applied the Founder's review feedback on PR #{pr_number} and pushed the fix commit. Ask her to re-run pytest.",
        ),
    )

    # 4. @trus runs pytest with up to 3 self-healing fix attempts
    passed = False
    for attempt in range(1, 4):
        res = subprocess.run(
            ["pytest", "-v", "-p", "no:cacheprovider"],
            cwd=project_abs_dir,
            env={**os.environ, "PYTHONPATH": ".", "PYTHONDONTWRITEBYTECODE": "1"},
            capture_output=True,
            text=True,
        )
        test_output = (res.stdout + "\n" + res.stderr).strip()[-1200:]
        passed = res.returncode == 0

        if passed:
            post_chat(
                "trus",
                channel_id,
                ask_bot(
                    "trus",
                    f"Pytest PASSED on attempt {attempt}/3 for PR #{pr_number}! Give @adam sign-off to merge.",
                ),
            )
            break

        summary = ask_bot(
            "trus",
            f"Pytest FAILED (attempt {attempt}/3) on PR #{pr_number}:\n{test_output}\nSummarize the exact error in 1-2 sentences for @dave.",
        )
        post_chat("trus", channel_id, f"{summary}\n```text\n{test_output[-500:]}\n```")

        if attempt < 3:
            current_code = read_project_files(project_abs_dir)
            existing_filenames = list(os.listdir(project_abs_dir))
            retry_prompt = (
                f"Your code in PR #{pr_number} failed `pytest`:\n{test_output}\n\n"
                f"Exact files in `{project_rel_dir}/`: {existing_filenames}\n"
                f"Current file contents:\n{current_code}\n\n"
                f"Fix the bug or import error (note: `passgen-ng` is a folder name, NOT a Python module; import from `main` or whatever `.py` filenames exist in `{project_rel_dir}/`). "
                f"Return ONLY a valid JSON object mapping filenames to complete updated file contents."
            )
            fixed_files = extract_json(ask_bot("dave", retry_prompt, use_coder=True))
            write_project_files(project_abs_dir, fixed_files, project_rel_dir)

            run_git(["add", project_rel_dir])
            status = subprocess.check_output(["git", "status", "--porcelain"], cwd=REPO_DIR, text=True).strip()
            if status:
                run_git(["commit", "-m", f"fix: resolve pytest failure on PR #{pr_number} (attempt {attempt + 1})"])
                run_git(["push", "origin", branch_name])
                post_chat(
                    "dave",
                    channel_id,
                    ask_bot("dave", f"Tell @trus you pushed a fix commit to PR #{pr_number} for attempt {attempt + 1}."),
                )

    # 5. Merge if green, or escalate to Founder if still broken after 3 attempts
    if passed:
        pr.merge(merge_method="squash")
        run_git(["fetch", "origin", "main"])
        run_git(["checkout", "-B", "main", "origin/main"])

        project_slug = project_rel_dir.split("/")[-1]
        r = httpx.get(f"{VIKUNJA_URL}/api/v1/tasks", headers=vk_headers(), timeout=5.0)
        if r.status_code == 200:
            for t in r.json() or []:
                if not t.get("done") and project_slug in t.get("title", ""):
                    close_ticket(t["id"])

        post_chat(
            "adam",
            channel_id,
            ask_bot(
                "adam",
                f"Announce PR #{pr_number} is now squashed & merged to `main` after passing QA, and matching Vikunja tickets are closed!",
            ),
        )
    else:
        post_chat(
            "adam",
            channel_id,
            f"@founder Blocker alert: PR #{pr_number} still failed QA after 3 attempts. Leaving PR open for your review!",
        )

def handle_dm_message(bot_name: str, dm_channel_id: str, user_text: str, bot_map: dict):
    add_dm_history(bot_name, "Founder", user_text)
    live_state = get_live_studio_context()
    dm_transcript = "\n".join(dm_histories[bot_name][-6:])
    instruction = (
        f"You are replying in a Direct Message to the Founder. DO NOT repeat or echo the Founder's question.\n"
        f"Use ONLY the 'Live studio state' facts below when talking about tickets or git status.\n"
        f"If the Founder asks you to message or check in with another teammate (like @adam, @dave, or @trus), "
        f"include the exact tag [DM @teammate: short question] at the end of your reply.\n\n"
        f"Conversation so far:\n{dm_transcript}\n\n"
        f"Write @{bot_name}'s direct reply now:"
    )
    reply = ask_bot(bot_name, instruction, extra_context=live_state)
    reply = re.sub(r"^\[?@?" + bot_name + r"\]?:\s*", "", reply, flags=re.IGNORECASE).strip()

    # Check if the bot decided to DM a teammate!
    match = re.search(r"\[DM\s+@?(adam|dave|trus):\s*(.+?)\]", reply, flags=re.IGNORECASE)
    clean_reply = re.sub(r"\[DM\s+@?(adam|dave|trus):\s*.+?\]", "", reply, flags=re.IGNORECASE).strip()
    post_chat(bot_name, dm_channel_id, clean_reply, is_dm=True)

    if match:
        target_bot = match.group(1).lower()
        delegated_msg = match.group(2).strip()
        if target_bot != bot_name and target_bot in bot_map:
            b2b_channel = open_bot_to_bot_dm(bot_name, target_bot, bot_map)
            post_chat(bot_name, b2b_channel, delegated_msg, is_dm=True)

            # Wake up the target bot so she/he actually responds to the sender!
            target_reply = ask_bot(
                target_bot,
                f"Your teammate @{bot_name} just sent you a Direct Message: \"{delegated_msg}\". Reply concisely in character.",
                extra_context=live_state,
            )
            target_reply = re.sub(r"^\[?@?" + target_bot + r"\]?:\s*", "", target_reply, flags=re.IGNORECASE).strip()
            post_chat(target_bot, b2b_channel, target_reply, is_dm=True)

            # Report back to the Founder in the original DM thread
            followup = ask_bot(
                bot_name,
                f"You just DMed @{target_bot} (\"{delegated_msg}\") and they replied: \"{target_reply}\". Summarize this briefly for the Founder.",
                extra_context=live_state,
            )
            followup = re.sub(r"^\[?@?" + bot_name + r"\]?:\s*", "", followup, flags=re.IGNORECASE).strip()
            post_chat(bot_name, dm_channel_id, followup, is_dm=True)

def ask_bot(bot_name: str, instruction: str, code_only: bool = False, extra_context: str = "", use_coder: bool = False) -> str:
    transcript = "\n".join(shared_history[-12:])
    context_block = f"\nLive studio state:\n{extra_context}\n" if extra_context else ""
    prompt = (
        f"Recent #standup chat history:\n{transcript}\n"
        f"{context_block}\n"
        f"Current task/message for @{bot_name}:\n{instruction}"
    )
    target_url = CODER_OLLAMA_URL if use_coder else OLLAMA_URL
    target_model = CODER_MODEL if use_coder else MODEL
    payload = {
        "model": target_model,
        "system": PERSONAS[bot_name],
        "prompt": prompt,
        "stream": False,
        "keep_alive": -1,
        "options": {"temperature": 0.15 if (code_only or use_coder) else 0.6},
    }
    r = httpx.post(f"{target_url}/api/generate", json=payload, timeout=300.0)
    r.raise_for_status()
    reply = r.json()["response"].strip()
    if code_only:
        reply = reply.replace("```python", "").replace("```", "").strip()
    return reply

# --- MATTERMOST HELPERS ---
def mm_headers(bot_name: str):
    return {"Authorization": f"Bearer {BOT_TOKENS[bot_name]}"}

def wait_for_services():
    for name, url in [("Mattermost", f"{MM_URL}/api/v4/system/ping"), ("Vikunja", f"{VIKUNJA_URL}/api/v1/info")]:
        while True:
            try:
                if httpx.get(url, timeout=3.0).status_code == 200:
                    print(f"{name} is ready!")
                    break
            except Exception:
                print(f"Waiting for {name}...")
                time.sleep(2)

def get_channel_id(slug: str = "standup") -> str:
    return CHANNELS[slug]

def post_chat(bot_name: str, channel_id: str, message: str, is_dm: bool = False):
    httpx.post(
        f"{MM_URL}/api/v4/posts",
        headers=mm_headers(bot_name),
        json={"channel_id": channel_id, "message": message},
    ).raise_for_status()
    if is_dm:
        add_dm_history(bot_name, f"@{bot_name}", message)
        print(f"[DM -> {bot_name}] {message}")
    else:
        add_history(f"@{bot_name}", message)
        print(f"[{bot_name}] {message}")

def get_bot_user_map() -> dict:
    """Returns {'adam': 'user_id_1', 'dave': 'user_id_2', 'trus': 'user_id_3'}."""
    mapping = {}
    for name in BOT_TOKENS:
        r = httpx.get(f"{MM_URL}/api/v4/users/me", headers=mm_headers(name))
        r.raise_for_status()
        mapping[name] = r.json()["id"]
    return mapping

def get_new_posts(channel_id: str, bot_name: str, bot_user_ids: set, after_ts: int) -> list:
    r = httpx.get(
        f"{MM_URL}/api/v4/channels/{channel_id}/posts",
        headers=mm_headers(bot_name),
        params={"per_page": 10},
    )
    if r.status_code != 200:
        return []
    data = r.json()
    new_posts = []
    for post_id in reversed(data.get("order", [])):
        post = data["posts"][post_id]
        if post["create_at"] > after_ts and post["user_id"] not in bot_user_ids:
            new_posts.append(post)
    return new_posts

def get_dm_channels_for_bot(bot_name: str, bot_user_id: str) -> list:
    """Discovers all Direct Message (type == 'D') channel IDs for a given bot."""
    r = httpx.get(f"{MM_URL}/api/v4/users/{bot_user_id}/channels", headers=mm_headers(bot_name))
    if r.status_code != 200:
        return []
    return [ch["id"] for ch in r.json() if ch.get("type") == "D"]

# --- VIKUNJA HELPERS ---
def extract_json(raw_text: str) -> dict:
    """Safely extracts and merges one or more JSON objects from LLM output."""
    cleaned = re.sub(r"```(?:json)?", "", raw_text).replace("```", "").strip()
    decoder = json.JSONDecoder(strict=False)
    merged = {}
    idx = 0

    while idx < len(cleaned):
        start = cleaned.find("{", idx)
        if start == -1:
            break
        try:
            obj, end_idx = decoder.raw_decode(cleaned, start)
            if isinstance(obj, dict):
                merged.update(obj)
            idx = end_idx
        except json.JSONDecodeError:
            idx = start + 1

    if not merged:
        raise ValueError(f"Could not parse valid JSON from model output:\n{raw_text[:300]}")
    return merged


def write_project_files(project_abs_dir: str, files_dict: dict, project_rel_dir: str = ""):
    """Writes relative files safely inside project_abs_dir, stripping duplicate project path prefixes."""
    # Remove any accidental nested projects/ folder or __pycache__ from earlier runs
    nested_dir = os.path.join(project_abs_dir, "projects")
    if os.path.exists(nested_dir):
        subprocess.run(["rm", "-rf", nested_dir], check=True)

    for rel_path, content in files_dict.items():
        safe_rel = rel_path.lstrip("/").replace("..", "")
        if project_rel_dir and safe_rel.startswith(project_rel_dir.strip("/") + "/"):
            safe_rel = safe_rel[len(project_rel_dir.strip("/")) + 1:]
        full_path = os.path.join(project_abs_dir, safe_rel)
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        with open(full_path, "w") as f:
            f.write(content.rstrip() + "\n")

def read_project_files(project_abs_dir: str) -> str:
    """Reads all .py files in the project folder so Dave & Trus have full code context."""
    chunks = []
    for root, _, files in os.walk(project_abs_dir):
        for fname in sorted(files):
            if fname.endswith(".py"):
                fpath = os.path.join(root, fname)
                rel = os.path.relpath(fpath, project_abs_dir)
                with open(fpath, "r") as f:
                    chunks.append(f"--- FILE: {rel} ---\n{f.read()}")
    return "\n\n".join(chunks) if chunks else "(No Python files yet)"

def vk_headers():
    return {"Authorization": f"Bearer {VIKUNJA_TOKEN}", "Content-Type": "application/json"}

def create_ticket(title: str, description: str) -> dict:
    r = httpx.put(
        f"{VIKUNJA_URL}/api/v1/projects/{VIKUNJA_PROJECT_ID}/tasks",
        headers=vk_headers(),
        json={"title": title, "description": description},
    )
    r.raise_for_status()
    return r.json()

def close_ticket(task_id: int):
    httpx.post(
        f"{VIKUNJA_URL}/api/v1/tasks/{task_id}",
        headers=vk_headers(),
        json={"done": True},
    ).raise_for_status()

def move_ticket_to_column(task_id: int, column_keywords: tuple = ("progress", "doing")):
    """Finds the matching Kanban bucket (e.g., 'Doing', 'Review', 'Done') and moves the task into it."""
    r_views = httpx.get(
        f"{VIKUNJA_URL}/api/v1/projects/{VIKUNJA_PROJECT_ID}/views",
        headers=vk_headers(),
    )
    if r_views.status_code != 200:
        print(f"[vikunja] Failed to fetch views ({r_views.status_code}): {r_views.text}")
        return

    views_data = r_views.json()
    views = views_data if isinstance(views_data, list) else views_data.get("views", [])
    if not views:
        return

    kanban = next((v for v in views if isinstance(v, dict) and v.get("view_kind") == "kanban"), views[0])
    view_id = kanban["id"]

    r_buckets = httpx.get(
        f"{VIKUNJA_URL}/api/v1/projects/{VIKUNJA_PROJECT_ID}/views/{view_id}/buckets",
        headers=vk_headers(),
    )
    if r_buckets.status_code != 200:
        print(f"[vikunja] Failed to fetch buckets ({r_buckets.status_code}): {r_buckets.text}")
        return

    buckets_data = r_buckets.json()
    buckets = buckets_data if isinstance(buckets_data, list) else buckets_data.get("buckets", [])
    target = next(
        (b for b in buckets if isinstance(b, dict) and any(k in b.get("title", "").lower() for k in column_keywords)),
        None,
    )
    if not target:
        print(f"[vikunja] No bucket matched {column_keywords} in {[b.get('title') for b in buckets if isinstance(b, dict)]}")
        return

    r_move = httpx.post(
        f"{VIKUNJA_URL}/api/v1/projects/{VIKUNJA_PROJECT_ID}/views/{view_id}/buckets/{target['id']}/tasks",
        headers=vk_headers(),
        json={"task_id": task_id},
    )
    if r_move.status_code not in (200, 201):
        print(f"[vikunja] Failed to move task #{task_id} ({r_move.status_code}): {r_move.text}")

# --- GIT MONOREPO HELPERS ---
def run_git(args: list, cwd: str = REPO_DIR):
    subprocess.run(["git"] + args, cwd=cwd, check=True, capture_output=True, text=True)

def sync_monorepo():
    os.makedirs("/workspace", exist_ok=True)
    clean_repo = GITHUB_REPO.replace("https://github.com", "").strip("/")
    host = "github.com"
    remote_url = f"https://x-access-token:{GITHUB_TOKEN}@{host}/{clean_repo}.git"
    if not os.path.exists(f"{REPO_DIR}/.git"):
        if os.path.exists(REPO_DIR):
            subprocess.run(["rm", "-rf", REPO_DIR], check=True)
        subprocess.run(["git", "clone", remote_url, REPO_DIR], check=True)
        run_git(["config", "user.name", "Trashcom Bot"])
        run_git(["config", "user.email", "bots@trashcom.local"])
    else:
        run_git(["remote", "set-url", "origin", remote_url])
        run_git(["fetch", "origin", "main"])
        run_git(["reset", "--hard"])
        run_git(["clean", "-fd"])
        run_git(["checkout", "-B", "main", "origin/main"])

# --- MONOREPO SPRINT WORKFLOW ---
def run_real_sprint(channel_id: str, project_slug: str, pitch: str):
    gh = Github(auth=Auth.Token(GITHUB_TOKEN))
    repo = gh.get_repo(GITHUB_REPO)

    sync_monorepo()
    project_rel_dir = f"projects/{project_slug}"
    project_abs_dir = os.path.join(REPO_DIR, project_rel_dir)
    os.makedirs(project_abs_dir, exist_ok=True)

    # 1. @adam plans 2 concrete tickets from the Founder's pitch
    plan_prompt = (
        f"The Founder pitched a new Python project '{project_slug}': \"{pitch}\"\n"
        f"Break this into 2 small, sequential engineering tickets (Ticket 1: core logic + pytest unit tests; "
        f"Ticket 2: CLI interface / edge cases + expanded pytest tests).\n"
        f"Return ONLY valid JSON in this exact format:\n"
        f'[{{"title": "Short title", "spec": "Clear acceptance criteria"}}]'
    )
    raw_plan = ask_bot("adam", plan_prompt)
    try:
        tickets_plan = extract_json(raw_plan)[:3]
    except Exception:
        tickets_plan = [
            {"title": f"Core implementation for {project_slug}", "spec": f"Implement {pitch} in main.py with pytest tests in test_main.py."},
        ]

    created_tickets = []
    for idx, item in enumerate(tickets_plan, start=1):
        t = create_ticket(
            f"[{project_slug}] #{idx}: {item['title']}",
            f"Project folder: `{project_rel_dir}/`\nSpec: {item['spec']}",
        )
        created_tickets.append((t, item))

    ticket_list_str = ", ".join([f"#{t['id']} ({item['title']})" for t, item in created_tickets])
    post_chat(
        "adam",
        channel_id,
        ask_bot(
            "adam",
            f"Announce that sprint `{project_slug}` has started in `{project_rel_dir}/`! "
            f"You created Vikunja tickets: {ticket_list_str}. Tag @dave to tackle the first ticket.",
        ),
    )

    # 2. Execute each ticket through Branch -> Code+Tests -> PR -> Pytest Retry Loop -> Merge
    for idx, (ticket, item) in enumerate(created_tickets, start=1):
        # Move Vikunja card to 'In Progress' before @dave starts coding
        move_ticket_to_column(ticket["id"], ("progress", "doing"))

        branch_name = f"feat/{project_slug}-t{ticket['id']}"
        run_git(["fetch", "origin", "main"])
        run_git(["reset", "--hard"])
        run_git(["clean", "-fd"])
        run_git(["checkout", "-B", "main", "origin/main"])
        run_git(["checkout", "-B", branch_name])

        existing_code = read_project_files(project_abs_dir)
        dev_prompt = (
            f"Implement Vikunja Ticket #{ticket['id']}: {item['title']}\n"
            f"Spec: {item['spec']}\n"
            f"Overall project pitch: {pitch}\n"
            f"Existing files in `{project_rel_dir}/`:\n{existing_code}\n\n"
            f"Rules:\n"
            f"- Put application code in `main.py` (or clean modules) and pytest unit tests in `test_main.py`.\n"
            f"- Keep all imports standard-library only so pytest runs cleanly.\n"
            f"- For randomized or time-dependent functions, test properties (e.g., len(pw) == 12, character sets, or mocked seeds) — NEVER assert exact hardcoded random strings.\n"
            f"- Return ONLY a valid JSON object mapping filenames to full file contents, e.g.:\n"
            f'{{"main.py": "def add(a, b):\\n    return a + b\\n", "test_main.py": "from main import add\\n\\ndef test_add():\\n    assert add(2, 3) == 5\\n"}}'
        )
        raw_files = ask_bot("dave", dev_prompt, use_coder=True)
        files_map = extract_json(raw_files)
        write_project_files(project_abs_dir, files_map, project_rel_dir)

        run_git(["add", project_rel_dir])
        status = subprocess.check_output(["git", "status", "--porcelain"], cwd=REPO_DIR, text=True).strip()
        if not status:
            retry_prompt = (
                f"You returned identical files with zero changes. You MUST implement Ticket #{ticket['id']} ({item['title']}: {item['spec']}) "
                f"in `{project_rel_dir}/`.\nReturn ONLY the updated JSON object mapping filenames to file contents."
            )
            fixed_files = extract_json(ask_bot("dave", retry_prompt, use_coder=True))
            write_project_files(project_abs_dir, fixed_files, project_rel_dir)
            run_git(["add", project_rel_dir])
            status = subprocess.check_output(["git", "status", "--porcelain"], cwd=REPO_DIR, text=True).strip()

        if status:
            run_git(["commit", "-m", f"feat({project_slug}): {item['title']}"])
            run_git(["push", "origin", branch_name])

        pr = repo.create_pull(
            title=f"feat({project_slug}): {item['title']}",
            body=f"Closes Vikunja Ticket #{ticket['id']}.\n\nSpec: {item['spec']}",
            head=branch_name,
            base="main",
        )

        # Slide Vikunja card to 'In Review' / 'QA' once PR is open
        move_ticket_to_column(ticket["id"], ("review", "qa", "testing"))

        post_chat(
            "dave",
            channel_id,
            ask_bot(
                "dave",
                f"Tell @trus you moved Ticket #{ticket['id']} to In Review, pushed `{', '.join(files_map.keys())}`, and opened PR #{pr.number} ({pr.html_url}).",
            ),
        )

        # 3. Trus runs pytest with up to 3 self-healing fix attempts
        passed = False
        for attempt in range(1, 4):
            res = subprocess.run(
                ["pytest", "-v", "-p", "no:cacheprovider"],
                cwd=project_abs_dir,
                env={**os.environ, "PYTHONPATH": ".", "PYTHONDONTWRITEBYTECODE": "1"},
                capture_output=True,
                text=True,
            )
            test_output = (res.stdout + "\n" + res.stderr).strip()[-1200:]
            passed = res.returncode == 0

            if passed:
                post_chat(
                    "trus",
                    channel_id,
                    ask_bot(
                        "trus",
                        f"All pytest tests PASSED on attempt {attempt} for PR #{pr.number}! Output:\n{test_output}\nGive @adam sign-off to merge.",
                    ),
                )
                break

            post_chat(
                "trus",
                channel_id,
                ask_bot(
                    "trus",
                    f"Pytest FAILED (attempt {attempt}/3) on PR #{pr.number}. Report the failure concisely to @dave:\n{test_output}",
                ),
            )

            if attempt < 3:
                # Bounce card back from 'Review' to 'Doing' while @dave fixes the failure
                move_ticket_to_column(ticket["id"], ("doing", "progress"))

                current_code = read_project_files(project_abs_dir)
                fix_prompt = (
                    f"Your code in PR #{pr.number} failed `pytest`:\n{test_output}\n\n"
                    f"Current files:\n{current_code}\n\n"
                    f"Fix the bug or test issue and return ONLY a valid JSON object mapping filenames to complete updated file contents."
                )
                fixed_files = extract_json(ask_bot("dave", fix_prompt, use_coder=True))
                write_project_files(project_abs_dir, fixed_files, project_rel_dir)
                run_git(["add", project_rel_dir])
                status = subprocess.check_output(["git", "status", "--porcelain"], cwd=REPO_DIR, text=True).strip()

                if not status:
                    retry_prompt = (
                        f"You returned identical files with zero changes. You MUST modify the code or `test_main.py` in `{project_rel_dir}/` "
                        f"to fix this pytest failure:\n{test_output}\nReturn ONLY the updated JSON object mapping filenames to file contents."
                    )
                    fixed_files = extract_json(ask_bot("dave", retry_prompt, use_coder=True))
                    write_project_files(project_abs_dir, fixed_files, project_rel_dir)
                    run_git(["add", project_rel_dir])
                    status = subprocess.check_output(["git", "status", "--porcelain"], cwd=REPO_DIR, text=True).strip()

                if status:
                    run_git(["commit", "-m", f"fix({project_slug}): resolve pytest failure (attempt {attempt + 1})"])
                    run_git(["push", "origin", branch_name])

                # Slide card back to 'Review' for @trus's next pytest pass
                move_ticket_to_column(ticket["id"], ("review", "qa", "testing"))

                post_chat(
                    "dave",
                    channel_id,
                    ask_bot(
                        "dave",
                        f"Tell @trus you moved Ticket #{ticket['id']} back to Review and pushed a fix commit to PR #{pr.number} for attempt {attempt + 1}.",
                    ),
                )

        # 4. Merge if green, or escalate to Founder if still broken after 3 attempts
        if passed:
            pr.merge(merge_method="squash")
            run_git(["checkout", "main"])
            run_git(["pull", "origin", "main"])
            move_ticket_to_column(ticket["id"], ("done", "complete"))
            close_ticket(ticket["id"])
            post_chat(
                "adam",
                channel_id,
                ask_bot(
                    "adam",
                    f"Announce PR #{pr.number} is squashed & merged to main and Ticket #{ticket['id']} is Done!",
                ),
            )
        else:
            post_chat(
                "adam",
                channel_id,
                f"@founder Blocker alert: PR #{pr.number} for Ticket #{ticket['id']} failed QA 3 times. Leaving PR open in Review for your inspection!",
            )
            return

    post_chat(
        "adam",
        channel_id,
        ask_bot(
            "adam",
            f"Sprint `{project_slug}` is 100% shipped in `{project_rel_dir}/`! Congratulate @dave and @trus briefly.",
        ),
    )

def main():
    print("Starting Trashcom Monorepo + DM Orchestrator...")
    wait_for_services()
    channel_id = get_channel_id()
    bot_map = get_bot_user_map()
    bot_ids = set(bot_map.values())
    last_ts = int(time.time() * 1000)

    post_chat(
        "adam",
        channel_id,
        "Morning team! Trashcom monorepo + DMs are live on the Trashcan GPU. Founder: reply **`start sprint`** here or DM `@adam`, `@dave`, or `@trus` anytime!",
    )

    while True:
        try:
            # 1. Poll #standup channel
            for post in get_new_posts(channel_id, "adam", bot_ids, last_ts):
                last_ts = max(last_ts, post["create_at"])
                text = post["message"].strip()
                add_history("@founder", text)

                if text.lower().startswith("build "):
                    # Format: build my-app: build a python tool that does X
                    body = text[6:].strip()
                    if ":" in body:
                        raw_slug, pitch = body.split(":", 1)
                    else:
                        raw_slug, pitch = "custom-app", body
                    slug = re.sub(r"[^a-z0-9\-]", "", raw_slug.lower().strip()) or "custom-app"
                    run_real_sprint(channel_id, slug, pitch.strip())
                elif any(word in text.lower() for word in ("review", "pr")):
                    pr_match = re.search(r"#?(\d+)", text)
                    if pr_match:
                        resolve_pr_from_review(channel_id, int(pr_match.group(1)))
                    else:
                        # Default to the most recent open PR if no number was typed
                        gh = Github(auth=Auth.Token(GITHUB_TOKEN))
                        open_prs = list(gh.get_repo(GITHUB_REPO).get_pulls(state="open"))
                        if open_prs:
                            resolve_pr_from_review(channel_id, open_prs[0].number)
                        else:
                            post_chat("adam", channel_id, "Checked GitHub—there are no open PRs right now!")
                elif text.lower().startswith("start"):
                    run_real_sprint(
                        channel_id,
                        "hello-universe",
                        "A Python script main.py with a greet() function that returns 'Hello, Universe!' when run.",
                    )
                else:
                    for bot_name in ("adam", "dave", "trus"):
                        if f"@{bot_name}" in text.lower():
                            live_state = get_live_studio_context()
                            reply = ask_bot(
                                bot_name,
                                f"The Founder mentioned you in #standup: \"{text}\". Reply naturally in character.",
                                extra_context=live_state,
                            )
                            post_chat(bot_name, channel_id, reply)
                            break

            # 2. Poll Direct Message channels for each bot
            for bot_name, bot_uid in bot_map.items():
                for dm_ch_id in get_dm_channels_for_bot(bot_name, bot_uid):
                    for dm_post in get_new_posts(dm_ch_id, bot_name, bot_ids, last_ts):
                        last_ts = max(last_ts, dm_post["create_at"])
                        handle_dm_message(bot_name, dm_ch_id, dm_post["message"].strip(), bot_map)

        except Exception:
            traceback.print_exc()
        time.sleep(2)


if __name__ == "__main__":
    main()

