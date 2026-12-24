from collections import deque
import json
import os
import re
import threading
from dotenv import load_dotenv
import yaml

HISTORY_LOCK = threading.Lock()

load_dotenv()

OLLAMA_URL = os.getenv("CHAT_OLLAMA_URL")
MODEL = os.getenv("CHAT_MODEL", "qwen2.5:3b")

CODER_OLLAMA_URL = os.getenv("CODER_OLLAMA_URL")
CODER_MODEL = os.getenv("CODER_MODEL", "qwen3-instruct-16k:4b")

MM_URL = os.getenv("MATTERMOST_URL")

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

SYSTEM_CHAT = {
    name: (cfg.get("system_chat") or cfg.get("system_prompt") or "").strip()
    for name, cfg in BOT_CONFIGS.items()
}

SYSTEM_CODER = {
    name: (cfg.get("system_coder") or cfg.get("system_prompt") or "").strip()
    for name, cfg in BOT_CONFIGS.items()
}

PERSONAS = SYSTEM_CHAT


def get_bot_by_role(role: str, default: str | None = None) -> str | None:
    """Finds whichever bot username holds the given role, or returns default."""
    return next((name for name, cfg in BOT_CONFIGS.items() if cfg.get("role") == role), default)


ADMIN_BOT = get_bot_by_role("admin")
DEV_BOT = get_bot_by_role("developer")
TESTER_BOT = get_bot_by_role("tester")
DEBUGGER_BOT = get_bot_by_role("debugger")
RESEARCHER_BOT = get_bot_by_role("researcher")


def pick_responder(text: str) -> str:
    """Routes by explicit @mention first, then by highest skill match count, else falls back to admin."""
    for name in BOT_CONFIGS:
        if re.search(rf"(?<!\w)@{re.escape(name)}\b", text, re.IGNORECASE):
            return name

    best_bot = ADMIN_BOT
    best_score = 0
    for name, cfg in BOT_CONFIGS.items():
        score = sum(
            1 for skill in cfg.get("skills", [])
            if re.search(rf"\b{re.escape(skill)}\b", text, re.IGNORECASE)
        )
        if score > best_score:
            best_score = score
            best_bot = name
    return best_bot


shared_history: deque[str] = deque(maxlen=50)
dm_histories: dict[str, deque[str]] = {name: deque(maxlen=25) for name in BOT_CONFIGS}


def add_history(speaker: str, text: str):
    with HISTORY_LOCK:
        shared_history.append(f"[{speaker}]: {text}")


def get_recent_history(limit: int = 10) -> list[str]:
    with HISTORY_LOCK:
        return list(shared_history)[-limit:]


def add_dm_history(bot_name: str, speaker: str, text: str):
    with HISTORY_LOCK:
        if bot_name not in dm_histories:
            dm_histories[bot_name] = deque(maxlen=25)
        dm_histories[bot_name].append(f"[{speaker}]: {text}")


def get_recent_dm_history(bot_name: str, limit: int = 20) -> list[str]:
    with HISTORY_LOCK:
        return list(dm_histories.get(bot_name, ()))[-limit:]

