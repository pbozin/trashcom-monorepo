import os
import json
import yaml
import httpx

ADMIN_USER = os.getenv("ADMIN_USER")
ADMIN_PASS = os.getenv("ADMIN_PASS")

MM_URL = os.getenv("MATTERMOST_URL")
TEAM_NAME = os.getenv("MM_TEAM_NAME")
CHANNEL_NAME = os.getenv("MM_CHANNEL_NAME")

with open("bots.yaml") as f:
    BOTS = yaml.safe_load(f)["bots"]

tokens = {}

with httpx.Client(base_url=f"{MM_URL}/api/v4") as client:
    r = client.post("/users/login", json={"login_id": ADMIN_USER, "password": ADMIN_PASS})
    r.raise_for_status()
    client.headers["Authorization"] = f"Bearer {r.headers['Token']}"

    team_id = client.get(f"/teams/name/{TEAM_NAME}").json()["id"]
    channel_id = client.get(f"/teams/name/{TEAM_NAME}/channels/name/{CHANNEL_NAME}").json()["id"]

    # Fetch existing bots so re-running is safe (idempotent)
    existing_bots = {b["username"]: b["user_id"] for b in client.get("/bots").json()}

    for username, cfg in BOTS.items():
        if username in existing_bots:
            user_id = existing_bots[username]
            client.put(f"/bots/{user_id}", json={"display_name": cfg["display_name"], "description": cfg["bio"]})
        else:
            b = client.post("/bots", json={"username": username, "display_name": cfg["display_name"], "description": cfg["bio"]}).json()
            user_id = b["user_id"]

        with open(cfg["avatar"], "rb") as img:
            client.post(f"/users/{user_id}/image", files={"image": img})

        client.post(f"/teams/{team_id}/members", json={"team_id": team_id, "user_id": user_id})
        client.post(f"/channels/{channel_id}/members", json={"user_id": user_id})

        tok = client.post(f"/users/{user_id}/tokens", json={"description": "trashcom-orchestrator"}).json()
        tokens[username] = tok["token"]

with open("bot_tokens.json", "w") as out:
    json.dump(tokens, out, indent=2)

print(f"Bootstrapped {len(tokens)} bots into bot_tokens.json!")
