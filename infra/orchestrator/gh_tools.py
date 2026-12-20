import os
import subprocess
from config import GITHUB_TOKEN, GITHUB_REPO, REPO_DIR
from github import Github, Auth
import py_compile
import re


MENTION_RE = re.compile(r"(?<![\w.`])@([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,37}[a-zA-Z0-9])?)\b")


def sanitize_github_mentions(text: str) -> str:
    parts = re.split(r"(```[\s\(\S\)]*?```)", text)
    for i in range(0, len(parts), 2):
        parts[i] = MENTION_RE.sub(r"`@\1`", parts[i])
    return "".join(parts)


def create_pr(repo, title: str, body: str, head: str, base: str = "main"):
    clean_body = sanitize_github_mentions(body)
    owner = repo.owner.login
    existing = list(repo.get_pulls(state="open", head=f"{owner}:{head}", base=base))
    if existing:
        pr = existing[0]
        pr.edit(title=title, body=clean_body)
        return pr
    return repo.create_pull(
        title=title,
        body=clean_body,
        head=head,
        base=base,
    )


def comment_on_pr(pr, body: str):
    return pr.create_issue_comment(sanitize_github_mentions(body))


def get_repo():
    gh = Github(auth=Auth.Token(GITHUB_TOKEN))
    return gh.get_repo(GITHUB_REPO)


def write_project_files(project_abs_dir: str, files_map: dict, project_rel_dir: str):
    for rel_path, content in files_map.items():
        # Guard against malformed LLM keys containing newlines, quotes, colons, or >120 chars
        if (
            not isinstance(rel_path, str)
            or not isinstance(content, str)
            or len(rel_path) > 120
            or "\n" in rel_path
            or '"' in rel_path
            or ":" in rel_path
        ):
            raise ValueError(f"Invalid filename key returned by LLM: {rel_path[:80]!r}")

        # Strip accidental project_rel_dir prefix if the LLM included it
        clean_rel = rel_path.removeprefix(f"{project_rel_dir}/").lstrip("/")
        full_path = os.path.join(project_abs_dir, clean_rel)
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(content)


def apply_and_push_files(project_rel_dir: str, files_map: dict, branch_name: str, commit_msg: str) -> tuple[bool, str]:
    """Writes files, stages them, and commits/pushes if changes exist. Returns (pushed, error_reason)."""
    if not files_map or not isinstance(files_map, dict):
        return False, "Output was empty or not a JSON dictionary mapping filenames to file contents."

    project_abs_dir = os.path.join(REPO_DIR, project_rel_dir)
    try:
        write_project_files(project_abs_dir, files_map, project_rel_dir)
    except ValueError as e:
        return False, f"{e}. Use ONLY bare filenames like 'main.py' or 'test_main.py' as JSON keys."

    run_git(["add", project_rel_dir])
    status = subprocess.check_output(["git", "status", "--porcelain"], cwd=REPO_DIR, text=True).strip()
    if not status:
        return False, "You returned identical files with zero changes."

    run_git(["commit", "-m", commit_msg])
    run_git(["push", "--force", "origin", branch_name])
    return True, ""



def run_pytest(project_rel_dir: str) -> tuple[bool, str]:
    abs_dir = os.path.join(REPO_DIR, project_rel_dir)

    # 1. Fast-fail syntax check (<50ms) before invoking pylint/pytest
    for root, _, files in os.walk(abs_dir):
        for fname in sorted(files):
            if fname.endswith(".py"):
                fpath = os.path.join(root, fname)
                try:
                    py_compile.compile(fpath, doraise=True)
                except py_compile.PyCompileError as e:
                    return False, f"SyntaxError in {os.path.relpath(fpath, abs_dir)}:\n{e.msg}"

    # 2. Static error check
    lint = subprocess.run(
        ["pylint", "-E", "."],
        cwd=abs_dir,
        env={**os.environ, "PYTHONPATH": abs_dir},
        capture_output=True,
        text=True,
        timeout=30,
    )
    if lint.returncode != 0:
        lint_out = (lint.stdout + "\n" + lint.stderr).strip()
        return False, f"pylint -E failed:\n{lint_out[-1200:]}"

    # 3. Unit tests
    try:
        res = subprocess.run(
            ["pytest", "-v"],
            cwd=abs_dir,
            env={**os.environ, "PYTHONPATH": abs_dir},
            capture_output=True,
            text=True,
            timeout=60,
        )
        combined = res.stdout + res.stderr
        if res.returncode == 5:
            return False, (
                "pytest collected 0 tests (exit code 5). You MUST create `test_main.py` "
                f"with `def test_...():` functions.\n{combined}"
            )
        return res.returncode == 0, combined
    except subprocess.TimeoutExpired as e:
        out = (e.stdout or b"").decode(errors="replace") if isinstance(e.stdout, bytes) else (e.stdout or "")
        err = (e.stderr or b"").decode(errors="replace") if isinstance(e.stderr, bytes) else (e.stderr or "")
        partial = (out + "\n" + err).strip()[-1200:]
        return False, (
            "pytest timed out after 60s (do NOT use real time.sleep() or infinite loops in tests; "
            f"mock time or use monkeypatch instead).\n{partial}"
        )


def get_latest_qa_feedback(repo, pr_number: int) -> str:
    """Returns only the most recent QA Failure report on the PR."""
    pr = repo.get_pull(pr_number)
    for c in reversed(list(pr.get_issue_comments())):
        if "### QA Failure" in (c.body or "") or "### QA / Dev Blocker" in (c.body or ""):
            return c.body[-2000:]
    comments = list(pr.get_issue_comments())
    return comments[-1].body[-2000:] if comments else ""


def get_latest_pr_feedback(repo, pr_number: int) -> str:
    """Fetches only the latest review/comment on a PR so retry prompts stay small and focused."""
    pr = repo.get_pull(pr_number)
    comments = list(pr.get_issue_comments())
    if comments:
        latest = comments[-1]
        return f"Latest comment by {latest.user.login}:\n{latest.body[-2000:]}"
    reviews = [r for r in pr.get_reviews() if r.body]
    if reviews:
        latest = reviews[-1]
        return f"Latest review ({latest.state}) by {latest.user.login}:\n{latest.body[-2000:]}"
    return "No written review comments found on GitHub yet."


def merge_pr_and_sync_main(pr):
    pr.merge(merge_method="squash")
    run_git(["fetch", "origin", "main"])
    run_git(["checkout", "-B", "main", "origin/main"])


def get_git_summary() -> str:
    """Returns a one-line summary of current branch and latest commit for live studio context."""
    if not os.path.exists(f"{REPO_DIR}/.git"):
        return ""
    try:
        branch = subprocess.check_output(["git", "branch", "--show-current"], cwd=REPO_DIR, text=True).strip()
        last_commit = subprocess.check_output(["git", "log", "-1", "--oneline"], cwd=REPO_DIR, text=True).strip()
        return f"Git Repo ({GITHUB_REPO}): current branch `{branch}`, latest commit `{last_commit}`"
    except Exception:
        return ""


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


def ensure_repo_cloned():
    os.makedirs("/workspace", exist_ok=True)

    clean_repo = GITHUB_REPO.replace("https://github.com", "").strip("/")
    remote_url = f"https://x-access-token:{GITHUB_TOKEN}@github.com/{clean_repo}.git"

    if not os.path.exists(f"{REPO_DIR}/.git"):
        if os.path.exists(REPO_DIR):
            subprocess.run(["rm", "-rf", REPO_DIR], check=True)
        subprocess.run(["git", "clone", remote_url, REPO_DIR], check=True)
        run_git(["config", "user.name", "Trashcom Bot"])
        run_git(["config", "user.email", "bots@trashcom.local"])
    else:
        run_git(["remote", "set-url", "origin", remote_url])


def prepare_branch(branch_name: str, from_main: bool = False):
    """Single-pass git sync: fetches once, resets cleanly, and checks out either a new branch from main or an existing remote branch."""
    ensure_repo_cloned()
    run_git(["reset", "--hard"])
    run_git(["clean", "-fd"])
    if from_main:
        run_git(["fetch", "origin", "main"])
        run_git(["checkout", "-B", "main", "origin/main"])
        run_git(["checkout", "-B", branch_name])
    else:
        run_git(["fetch", "origin", branch_name])
        run_git(["checkout", "-B", branch_name, f"origin/{branch_name}"])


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


def run_git(args: list, cwd: str = REPO_DIR):
    try:
        subprocess.run(["git"] + args, cwd=cwd, check=True, capture_output=True, text=True)
    except subprocess.CalledProcessError as e:
        print(f"[git error] {' '.join(args)}:\n{e.stderr}")
        raise

