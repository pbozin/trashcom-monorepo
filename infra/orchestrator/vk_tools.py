import httpx
import time 
from config import VIKUNJA_URL, VIKUNJA_TOKEN, VIKUNJA_PROJECT_ID

CLIENT = httpx.Client(timeout=10.0)

def vk_headers():
    return {"Authorization": f"Bearer {VIKUNJA_TOKEN}", "Content-Type": "application/json"}


def _vk_request(method: str, path: str, raise_for_status: bool = True, **kwargs) -> httpx.Response:
    url = f"{VIKUNJA_URL}{path}"
    kwargs.setdefault("headers", vk_headers())
    for attempt in range(5):
        r = CLIENT.request(method, url, **kwargs)
        if r.status_code == 500 and "database is locked" in r.text and attempt < 4:
            time.sleep(0.2 * (2 ** attempt))  # 0.2s, 0.4s, 0.8s, 1.6s
            continue
        if raise_for_status:
            r.raise_for_status()
        return r
    return r


def create_ticket(title: str, description: str) -> dict:
    return _vk_request(
        "PUT",
        f"/api/v1/projects/{VIKUNJA_PROJECT_ID}/tasks",
        json={"title": title, "description": description},
    ).json()


def close_ticket(task_id: int):
    _vk_request("POST", f"/api/v1/tasks/{task_id}", json={"done": True})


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
    r = CLIENT.get(
        f"{VIKUNJA_URL}/api/v1/tasks",
        headers=vk_headers(),
        timeout=5.0,
    )
    r.raise_for_status()
    all_tasks = r.json() or []
    return [t for t in all_tasks if t.get("project_id") == VIKUNJA_PROJECT_ID]


def close_tickets_for_project(project_slug: str):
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
    proj = CLIENT.get(f"{VIKUNJA_URL}/api/v2/projects/{proj_id}", headers=vk_headers(), timeout=5.0).json()
    view = next((v for v in proj.get("views", []) if v.get("view_kind") == "kanban"), None)
    if not view:
        return None, []
    raw = CLIENT.get(
        f"{VIKUNJA_URL}/api/v2/projects/{proj_id}/views/{view['id']}/buckets",
        headers=vk_headers(),
        timeout=5.0,
    ).json()
    return view["id"], (raw.get("items", []) if isinstance(raw, dict) else raw)


def get_tickets_by_stage(keywords: tuple) -> list[dict]:
    """Returns open project tasks sitting in Kanban buckets matching any keyword."""
    view_id, _ = kanban_buckets(VIKUNJA_PROJECT_ID)
    if not view_id:
        return []
    r = CLIENT.get(
        f"{VIKUNJA_URL}/api/v1/projects/{VIKUNJA_PROJECT_ID}/views/{view_id}/tasks",
        headers=vk_headers(),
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
    r = CLIENT.get(
        f"{VIKUNJA_URL}/api/v1/tasks/{task_id}/comments",
        headers=vk_headers(),
        timeout=15.0,
    )
    if r.status_code != 200:
        return ""
    comments = r.json() or []
    return "\n\n---\n".join(c.get("comment", "") for c in comments if c.get("comment"))


def ensure_bucket(title: str = "Blocking"):
    """Creates a Kanban bucket on the default project view if it does not exist yet."""
    view_id, buckets = kanban_buckets(VIKUNJA_PROJECT_ID)
    if not view_id:
        return
    if any(isinstance(b, dict) and b.get("title", "").strip().lower() == title.lower() for b in buckets):
        return
    done_bucket = next((b for b in buckets if isinstance(b, dict) and "done" in b.get("title", "").lower()), None)
    pos = (done_bucket["position"] + 100) if done_bucket and done_bucket.get("position") else 9999
    CLIENT.post(
        f"{VIKUNJA_URL}/api/v2/projects/{VIKUNJA_PROJECT_ID}/views/{view_id}/buckets",
        headers=vk_headers(),
        json={"title": title, "position": pos},
        timeout=15.0,
    ).raise_for_status()



def link_blocking_ticket(blocker_task_id: int, blocked_task_id: int):
    """Marks blocked_task_id as blocked by blocker_task_id in Vikunja."""
    CLIENT.put(
        f"{VIKUNJA_URL}/api/v1/tasks/{blocked_task_id}/relations",
        headers=vk_headers(),
        json={"other_task_id": blocker_task_id, "relation_kind": "blocked"},
        timeout=15.0,
    ).raise_for_status()


def move_ticket_to_column(task_id: int, column_keywords: tuple = ("progress", "doing")):
    """Moves a task into the matching Kanban bucket, auto-creating 'Blocking' if needed."""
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

    r_move = _vk_request("POST", f"/api/v1/projects/{VIKUNJA_PROJECT_ID}/views/{view_id}/buckets/{target['id']}/tasks",
                         raise_for_status=False,
                         json={"task_id": task_id})

    if r_move.status_code not in (200, 201):
        print(f"[vikunja] Failed to move task #{task_id} ({r_move.status_code}): {r_move.text}")

