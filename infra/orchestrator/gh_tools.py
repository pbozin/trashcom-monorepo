import os
import subprocess
import httpx 
from config import GITHUB_TOKEN, GITHUB_REPO, REPO_DIR
from github import Github, Auth
import re


MENTION_RE = re.compile(r"(?<![\w.`])@([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,37}[a-zA-Z0-9])?)\b")


def sanitize_github_mentions(text: str) -> str:
    parts = re.split(r"(```[\s\(\S\)]*?```)", text)
    for i in range(0, len(parts), 2):
        parts[i] = MENTION_RE.sub(r"`@\1`", parts[i])
    return "".join(parts)


def create_pr(repo, title: str, body: str, head: str, base: str = "main"):
    return repo.create_pull(
        title=title,
        body=sanitize_github_mentions(body),
        head=head,
        base=base,
    )


def comment_on_pr(pr, body: str):
    return pr.create_issue_comment(sanitize_github_mentions(body))


def get_repo():
    gh = Github(auth=Auth.Token(GITHUB_TOKEN))
    return gh.get_repo(GITHUB_REPO)


def checkout_branch(branch_name: str):
    sync_monorepo()
    run_git(["fetch", "origin", branch_name])
    run_git(["checkout", "-B", branch_name, f"origin/{branch_name}"])


def apply_and_push_files(project_rel_dir: str, files_map: dict, branch_name: str, commit_msg: str) -> bool:
    """Writes files, stages them, and commits/pushes if changes exist. Returns True if pushed."""
    project_abs_dir = os.path.join(REPO_DIR, project_rel_dir)
    write_project_files(project_abs_dir, files_map, project_rel_dir)
    run_git(["add", project_rel_dir])
    status = subprocess.check_output(["git", "status", "--porcelain"], cwd=REPO_DIR, text=True).strip()
    if not status:
        return False
    run_git(["commit", "-m", commit_msg])
    run_git(["push", "--force", "origin", branch_name])
    return True


def run_pytest(project_rel_dir: str) -> tuple[bool, str]:
    abs_dir = os.path.join(REPO_DIR, project_rel_dir)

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

    try:
        res = subprocess.run(
            ["pytest", "-v"],
            cwd=abs_dir,
            env={**os.environ, "PYTHONPATH": abs_dir},
            capture_output=True,
            text=True,
            timeout=60,
        )
        return res.returncode == 0, res.stdout + res.stderr
    except subprocess.TimeoutExpired as e:
        out = (e.stdout or b"").decode(errors="replace") if isinstance(e.stdout, bytes) else (e.stdout or "")
        err = (e.stderr or b"").decode(errors="replace") if isinstance(e.stderr, bytes) else (e.stderr or "")
        partial = (out + "\n" + err).strip()[-1200:]
        return False, (
            "pytest timed out after 60s (do NOT use real time.sleep() or infinite loops in tests; "
            f"mock time or use monkeypatch instead).\n{partial}"
        )


def merge_pr_and_sync_main(pr):
    pr.merge(merge_method="squash")
    run_git(["fetch", "origin", "main"])
    run_git(["checkout", "-B", "main", "origin/main"])


def create_feature_branch(project_rel_dir: str, branch_name: str):
    """Ensures project folder exists, resets to clean main, and checks out a fresh feature branch."""
    os.makedirs(os.path.join(REPO_DIR, project_rel_dir), exist_ok=True)
    run_git(["fetch", "origin", "main"])
    run_git(["reset", "--hard"])
    run_git(["clean", "-fd"])
    run_git(["checkout", "-B", "main", "origin/main"])
    run_git(["checkout", "-B", branch_name])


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


def write_project_files(project_abs_dir: str, files_dict: dict, project_rel_dir: str = ""):
    """Writes relative files safely inside project_abs_dir, stripping duplicate project path prefixes."""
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


def run_git(args: list, cwd: str = REPO_DIR):
    try:
        subprocess.run(["git"] + args, cwd=cwd, check=True, capture_output=True, text=True)
    except subprocess.CalledProcessError as e:
        print(f"[git error] {' '.join(args)}:\n{e.stderr}")
        raise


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

