import os
import json
import yaml
from dotenv import load_dotenv
import threading

HISTORY_LOCK = threading.Lock()

load_dotenv()

OLLAMA_URL = os.getenv("CHAT_OLLAMA_URL")
MODEL = os.getenv("CHAT_MODEL", "qwen2.5:3b")

CODER_OLLAMA_URL = os.getenv("CODER_OLLAMA_URL")
CODER_MODEL = os.getenv("CODER_MODEL", "qwen3-instruct-16k:4b" )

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


def pick_responder(text: str) -> str:
    """Routes by explicit @mention first, then by matching bot skills, else falls back to admin."""
    lower = text.lower()
    for name in BOT_CONFIGS:
        if f"@{name}" in lower:
            return name
    for name, cfg in BOT_CONFIGS.items():
        if any(skill in lower for skill in cfg.get("skills", [])):
            return name
    return ADMIN_BOT


shared_history = []
dm_histories = {name: [] for name in BOT_CONFIGS}

def add_history(speaker: str, text: str):
    with HISTORY_LOCK:
        shared_history.append(f"[{speaker}]: {text}")
        if len(shared_history) > 50:
            shared_history.pop(0)

def add_dm_history(bot_name: str, speaker: str, text: str):
    with HISTORY_LOCK:
        dm_histories.setdefault(bot_name, []).append(f"[{speaker}]: {text}")
        if len(dm_histories[bot_name]) > 25:
            dm_histories[bot_name].pop(0)

