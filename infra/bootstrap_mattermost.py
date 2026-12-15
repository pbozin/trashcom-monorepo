import os
import json
import yaml
import httpx
from dotenv import load_dotenv

load_dotenv()

with open("infra/bots.yaml") as f:
    CONFIG = yaml.safe_load(f)

TEAM_NAME = CONFIG["team"]
CHANNELS = CONFIG["channels"]
BOTS = CONFIG["bots"]
ADMIN_USER = os.getenv("MM_ADMIN_USER", "founder")
ADMIN_PASS = os.getenv("MM_ADMIN_PASS", "12345678")
ADMIN_EMAIL = os.getenv("MM_ADMIN_EMAIL", f"{ADMIN_USER}@{TEAM_NAME}.local")
MM_URL = os.getenv("MATTERMOST_URL", "http://mattermost:8065").rstrip("/")

state = {"tokens": {}, "channels": {}}

with httpx.Client(base_url=f"{MM_URL}/api/v4", timeout=30.0) as client:
    # 1. Try logging in as Founder; if user doesn't exist yet, create the first system_admin user
    login_resp = client.post("/users/login", json={"login_id": ADMIN_USER, "password": ADMIN_PASS})
    if login_resp.status_code != 200:
        print(f"Founder '{ADMIN_USER}' not found—creating initial system_admin user...")
        create_resp = client.post(
            "/users",
            json={
                "email": ADMIN_EMAIL,
                "username": ADMIN_USER,
                "password": ADMIN_PASS,
            },
        )
        create_resp.raise_for_status()
        login_resp = client.post("/users/login", json={"login_id": ADMIN_USER, "password": ADMIN_PASS})
        login_resp.raise_for_status()

    client.headers["Authorization"] = f"Bearer {login_resp.headers['Token']}"
    founder_id = login_resp.json()["id"]

    # 2. Ensure Personal Access Tokens & Bot Accounts are enabled in Mattermost System Console
    cfg_resp = client.get("/config")
    if cfg_resp.status_code == 200:
        server_cfg = cfg_resp.json()
        server_cfg.setdefault("ServiceSettings", {})["EnableUserAccessTokens"] = True
        server_cfg.setdefault("ServiceSettings", {})["EnableBotAccountCreation"] = True
        client.put("/config", json=server_cfg)

    # 3. Create or fetch the Team
    team_resp = client.get(f"/teams/name/{TEAM_NAME}")
    if team_resp.status_code == 200:
        team_id = team_resp.json()["id"]
    else:
        print(f"Creating team '{TEAM_NAME}'...")
        new_team = client.post(
            "/teams",
            json={
                "name": TEAM_NAME,
                "display_name": TEAM_NAME.capitalize(),
                "type": "O",
            },
        )
        new_team.raise_for_status()
        team_id = new_team.json()["id"]

    # 4. Create or fetch all configured Channels & enroll Founder
    existing_ch = {
        c["name"]: c["id"]
        for c in client.get(f"/teams/{team_id}/channels").json()
    }
    for ch_slug, ch_cfg in CHANNELS.items():
        if ch_slug in existing_ch:
            ch_id = existing_ch[ch_slug]
        else:
            ch = client.post(
                "/channels",
                json={
                    "team_id": team_id,
                    "name": ch_slug,
                    "display_name": ch_cfg["display_name"],
                    "type": ch_cfg.get("type", "O"),
                    "purpose": ch_cfg.get("purpose", ""),
                },
            )
            ch.raise_for_status()
            ch_id = ch.json()["id"]

        client.post(f"/channels/{ch_id}/members", json={"user_id": founder_id})
        state["channels"][ch_slug] = ch_id

    # 5. Create or update Bots, upload avatars, enroll in Team + Channels, and save tokens
    existing_bots = {b["username"]: b["user_id"] for b in client.get("/bots").json()}

    for username, cfg in BOTS.items():
        if username in existing_bots:
            user_id = existing_bots[username]
            client.put(
                f"/bots/{user_id}",
                json={"display_name": cfg["display_name"], "description": cfg["bio"]},
            )
        else:
            b = client.post(
                "/bots",
                json={
                    "username": username,
                    "display_name": cfg["display_name"],
                    "description": cfg["bio"],
                },
            )
            b.raise_for_status()
            user_id = b.json()["user_id"]

        if os.path.exists(cfg["avatar"]):
            with open(cfg["avatar"], "rb") as img:
                client.post(f"/users/{user_id}/image", files={"image": img})

        client.post(f"/teams/{team_id}/members", json={"team_id": team_id, "user_id": user_id})
        for ch_id in state["channels"].values():
            client.post(f"/channels/{ch_id}/members", json={"user_id": user_id})

        tok = client.post(
            f"/users/{user_id}/tokens",
            json={"description": "trashcom-orchestrator"},
        )
        tok.raise_for_status()
        state["tokens"][username] = tok.json()["token"]

with open("infra/bot_tokens.json", "w") as out:
    json.dump(state, out, indent=2)

print(f"Bootstrap complete: Founder '{ADMIN_USER}', {len(state['channels'])} channels, and {len(state['tokens'])} bots ready!")
