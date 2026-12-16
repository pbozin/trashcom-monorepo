import os
import json
import yaml
import httpx
from dotenv import load_dotenv

load_dotenv()

VIKUNJA_URL = os.getenv("VIKUNJA_URL", "http://vikunja:3456").rstrip("/")
ADMIN_USER = os.getenv("MM_ADMIN_USER", "founder")
ADMIN_PASS = os.getenv("MM_ADMIN_PASS")
ADMIN_EMAIL = os.getenv("MM_ADMIN_EMAIL", f"{ADMIN_USER}@trashcom.local")

with open("infra/bots.yaml") as f:
    CONFIG = yaml.safe_load(f)

PROJECT_TITLE = CONFIG.get("team", "trashcom").capitalize()
STATE_FILE = "infra/bot_tokens.json"

# Load existing state written by bootstrap_mattermost.py
if os.path.exists(STATE_FILE):
    with open(STATE_FILE) as f:
        state = json.load(f)
else:
    state = {"tokens": {}, "channels": {}}

with httpx.Client(base_url=f"{VIKUNJA_URL}/api/v1", timeout=30.0) as client:
    # 1. Try logging in; if user doesn't exist yet on a blank DB, register first
    login_resp = client.post("/login", json={"username": ADMIN_USER, "password": ADMIN_PASS})
    if login_resp.status_code != 200:
        print(f"Vikunja user '{ADMIN_USER}' not found—registering...")
        reg_resp = client.post(
            "/register",
            json={
                "username": ADMIN_USER,
                "email": ADMIN_EMAIL,
                "password": ADMIN_PASS,
            },
        )
        reg_resp.raise_for_status()
        login_resp = client.post("/login", json={"username": ADMIN_USER, "password": ADMIN_PASS})
        login_resp.raise_for_status()

    jwt_token = login_resp.json()["token"]
    client.headers["Authorization"] = f"Bearer {jwt_token}"

    # 2. Create or fetch the Trashcom project
    projects = client.get("/projects").json() or []
    existing = next((p for p in projects if p["title"].lower() == PROJECT_TITLE.lower()), None)

    if existing:
        project_id = existing["id"]
    else:
        proj_resp = client.put(
            "/projects",
            json={
                "title": PROJECT_TITLE,
                "description": "Autonomous AI software studio backlog & sprints",
            },
        )
        proj_resp.raise_for_status()
        project_id = proj_resp.json()["id"]

    # 2b. Ensure a 'Review' bucket exists on the Kanban board (via Vikunja v2 API)
    v2_headers = {"Authorization": f"Bearer {jwt_token}"}
    proj_v2 = httpx.get(
        f"{VIKUNJA_URL}/api/v2/projects/{project_id}",
        headers=v2_headers,
    ).json()
    views = proj_v2.get("views", [])
    kanban = next((v for v in views if v.get("view_kind") == "kanban"), None)

    if kanban:
        view_id = kanban["id"]
        raw_b = httpx.get(
            f"{VIKUNJA_URL}/api/v2/projects/{project_id}/views/{view_id}/buckets",
            headers=v2_headers,
        ).json()
        buckets = raw_b.get("items", []) if isinstance(raw_b, dict) else raw_b

        if not any(b.get("title", "").lower() == "review" for b in buckets):
            done_bucket = next((b for b in buckets if "done" in b.get("title", "").lower()), None)
            pos = (done_bucket["position"] - 1) if done_bucket and done_bucket.get("position") else 2500
            httpx.post(
                f"{VIKUNJA_URL}/api/v2/projects/{project_id}/views/{view_id}/buckets",
                headers=v2_headers,
                json={"title": "Review", "position": pos},
            ).raise_for_status()
        if not any(b.get("title", "").lower() == "blocking" for b in buckets):
            done_bucket = next((b for b in buckets if "done" in b.get("title", "").lower()), None)
            pos = (done_bucket["position"] + 100) if done_bucket and done_bucket.get("position") else 9999
            httpx.post(
                f"{VIKUNJA_URL}/api/v2/projects/{project_id}/views/{view_id}/buckets",
                headers=v2_headers,
                json={"title": "Blocking", "position": pos},
            ).raise_for_status()

    # 3. Fetch founder user ID and valid API permission routes
    user_id = client.get("/user").json()["id"]
    routes = client.get("/routes").json()

    perms = {group: list(actions.keys()) for group, actions in routes.items()}

    # 4. Generate persistent API token via /api/v2/tokens
    tok_resp = httpx.post(
        f"{VIKUNJA_URL}/api/v2/tokens",
        headers={"Authorization": f"Bearer {jwt_token}"},
        json={
            "title": "trashcom-orchestrator",
            "owner_id": user_id,
            "expires_at": "2030-01-01T00:00:00Z",
            "permissions": perms,
        },
        timeout=30.0,
    )
    tok_resp.raise_for_status()
    api_token = tok_resp.json()["token"]

state["vikunja"] = {
    "token": api_token,
    "project_id": project_id,
}

with open(STATE_FILE, "w") as out:
    json.dump(state, out, indent=2)

print(f"Vikunja bootstrap complete: Project '{PROJECT_TITLE}' (ID={project_id}) & API token saved!")
