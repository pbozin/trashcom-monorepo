import httpx
import threading
import time
from config import VIKUNJA_URL, VIKUNJA_TOKEN, VIKUNJA_PROJECT_ID

_VK_WRITE_LOCK = threading.RLock()
_THREAD_LOCAL = threading.local()


def _get_client() -> httpx.Client:
    """Gives each worker thread its own connection pool."""
    if not hasattr(_THREAD_LOCAL, "client"):
        _THREAD_LOCAL.client = httpx.Client(timeout=15.0)
    return _THREAD_LOCAL.client


def vk_headers() -> dict:
    return {
        "Authorization": f"Bearer {VIKUNJA_TOKEN}",
        "Content-Type": "application/json",
    }


def _vk_request(method: str, path: str, raise_for_status: bool = True, **kwargs) -> httpx.Response:
    url = f"{VIKUNJA_URL}{path}"
    kwargs.setdefault("headers", vk_headers())
    client = _get_client()

    if method in ("POST", "PUT", "DELETE"):
        with _VK_WRITE_LOCK:
            r = client.request(method, url, **kwargs)
            if r.status_code == 500:
                time.sleep(0.3)
                r = client.request(method, url, **kwargs)
            time.sleep(0.15)  # Rate/DB-lock pacing inside the lock
    else:
        r = client.request(method, url, **kwargs)

    if raise_for_status:
        r.raise_for_status()
    return r


def ensure_bucket(title: str = "Blocking"):
    """Thread-safe bucket creation (double-checked under write lock)."""
    with _VK_WRITE_LOCK:
        view_id, buckets = kanban_buckets(VIKUNJA_PROJECT_ID)
        if not view_id:
            return
        if any(isinstance(b, dict) and b.get("title", "").strip().lower() == title.lower() for b in buckets):
            return
        done_bucket = next((b for b in buckets if isinstance(b, dict) and "done" in b.get("title", "").lower()), None)
        pos = (done_bucket["position"] + 100) if done_bucket and done_bucket.get("position") else 9999
        _vk_request(
            "POST",
            f"/api/v2/projects/{VIKUNJA_PROJECT_ID}/views/{view_id}/buckets",
            json={"title": title, "position": pos},
        )


def claim_ticket(
    task_id: int,
    from_keywords: tuple = ("todo", "backlog", "open"),
    to_keywords: tuple = ("progress", "doing"),
) -> bool:
    """
    Atomically claims a ticket if and only if it is still in `from_keywords` and not done.
    Returns True if this thread won the claim, False if another thread already took it.
    """
    with _VK_WRITE_LOCK:
        available = get_tickets_by_stage(from_keywords)
        if not any(t["id"] == task_id for t in available):
            return False  # Already claimed or closed by another worker
        move_ticket_to_column(task_id, to_keywords)
        return True


def create_ticket(title: str, description: str) -> dict:
    return _vk_request(
        "PUT",
        f"/api/v1/projects/{VIKUNJA_PROJECT_ID}/tasks",
        json={"title": title, "description": description},
    ).json()


def close_ticket(task_id: int):
    with _VK_WRITE_LOCK:
        task = _vk_request("GET", f"/api/v1/tasks/{task_id}").json()
        update_ticket(
            task_id,
            task.get("title", f"Ticket #{task_id}"),
            task.get("description", ""),
            done=True,
        )


def add_ticket_comment(task_id: int, comment_text: str):
    _vk_request(
        "PUT",
        f"/api/v1/tasks/{task_id}/comments",
        json={"comment": comment_text},
    )


def update_ticket(task_id: int, title: str, description: str, done: bool = False):
    clean_desc = description.replace("\ufffc", "").strip()
    _vk_request(
        "POST",
        f"/api/v1/tasks/{task_id}",
        json={"title": title, "description": clean_desc[:3500], "done": done},
    )


def get_project_tasks() -> list[dict]:
    """Returns all tasks belonging to VIKUNJA_PROJECT_ID."""
    r = _vk_request("GET", "/api/v1/tasks", timeout=5.0)
    all_tasks = r.json() or []
    return [t for t in all_tasks if t.get("project_id") == VIKUNJA_PROJECT_ID]


def close_tickets_for_project(project_slug: str):
    with _VK_WRITE_LOCK:
        for t in get_project_tasks():
            if not t.get("done") and project_slug in t.get("title", ""):
                close_ticket(t["id"])


def get_board_summary() -> str:
    """Formats a human-readable summary of open, blocked, and closed tickets + latest comments."""
    try:
        tasks = get_project_tasks()
        if not tasks:
            return "Vikunja Board: 0 tickets exist."
        blocked_ids = {t["id"] for t in get_tickets_by_stage(("blocking", "blocked"))}
        open_tasks = [t for t in tasks if not t.get("done")]
        done_tasks = [t for t in tasks if t.get("done")]
        lines = [f"Vikunja Board Summary: {len(open_tasks)} OPEN ({len(blocked_ids)} BLOCKING), {len(done_tasks)} DONE."]
        for t in tasks[-8:]:
            if t.get("done"):
                status = "DONE (Closed)"
            elif t["id"] in blocked_ids:
                status = "BLOCKING (Needs Debugger)"
            else:
                status = "OPEN"
            lines.append(f"- Ticket #{t['id']}: {t['title']} -> STATUS: {status}")
            if not t.get("done"):
                comments = get_ticket_comments(t["id"])
                if comments:
                    lines.append(f"  Latest comment on Ticket #{t['id']}:\n{comments[-800:]}")
        return "\n".join(lines)
    except httpx.HTTPStatusError as e:
        return f"Vikunja API returned HTTP {e.response.status_code}"
    except Exception as e:
        return f"Vikunja lookup error: {e}"


def kanban_buckets(proj_id: int) -> tuple[int | None, list[dict]]:
    proj = _vk_request("GET", f"/api/v2/projects/{proj_id}", timeout=5.0).json()
    view = next((v for v in proj.get("views", []) if v.get("view_kind") == "kanban"), None)
    if not view:
        return None, []
    raw = _vk_request("GET", f"/api/v2/projects/{proj_id}/views/{view['id']}/buckets", timeout=5.0).json()
    return view["id"], (raw.get("items", []) if isinstance(raw, dict) else raw)


def get_tickets_by_stage(keywords: tuple) -> list[dict]:
    """Returns open project tasks sitting in Kanban buckets matching any keyword."""
    view_id, _ = kanban_buckets(VIKUNJA_PROJECT_ID)
    if not view_id:
        return []
    r = _vk_request(
        "GET",
        f"/api/v1/projects/{VIKUNJA_PROJECT_ID}/views/{view_id}/tasks",
        raise_for_status=False,
        timeout=5.0,
    )
    if r.status_code != 200:
        return []
    raw = r.json()
    buckets = raw.get("items", []) if isinstance(raw, dict) else raw
    matched = []
    for b in buckets:
        if isinstance(b, dict) and any(k in b.get("title", "").lower() for k in keywords):
            for t in b.get("tasks") or []:
                if not t.get("done"):
                    matched.append(t)
    return matched


def get_ticket_comments(task_id: int) -> str:
    """Fetches all comments on a Vikunja ticket formatted for an LLM debugger."""
    r = _vk_request(
        "GET",
        f"/api/v1/tasks/{task_id}/comments",
        raise_for_status=False,
        timeout=15.0,
    )
    if r.status_code != 200:
        return ""
    comments = r.json() or []
    return "\n\n---\n".join(c.get("comment", "") for c in comments if c.get("comment"))


def link_blocking_ticket(blocker_task_id: int, blocked_task_id: int):
    """Marks blocked_task_id as blocked by blocker_task_id in Vikunja."""
    _vk_request(
        "PUT",
        f"/api/v1/tasks/{blocked_task_id}/relations",
        json={"other_task_id": blocker_task_id, "relation_kind": "blocked"},
    )


def move_ticket_to_column(task_id: int, column_keywords: tuple = ("progress", "doing")):
    """Moves a task into the matching Kanban bucket, auto-creating 'Blocking' if needed."""
    with _VK_WRITE_LOCK:
        if any("block" in k for k in column_keywords):
            ensure_bucket("Blocking")

        view_id, buckets = kanban_buckets(VIKUNJA_PROJECT_ID)
        if not view_id:
            return

        target = next(
            (b for b in buckets if isinstance(b, dict) and any(k in b.get("title", "").lower() for k in column_keywords)),
            None,
        )
        if not target:
            print(f"[vikunja] No bucket matched {column_keywords} in {[b.get('title') for b in buckets if isinstance(b, dict)]}")
            return

        r_move = _vk_request(
            "POST",
            f"/api/v1/projects/{VIKUNJA_PROJECT_ID}/views/{view_id}/buckets/{target['id']}/tasks",
            raise_for_status=False,
            json={"task_id": task_id},
        )

        if r_move.status_code not in (200, 201):
            print(f"[vikunja] Failed to move task #{task_id} ({r_move.status_code}): {r_move.text}")
