import threading
import time
import httpx
from config import (
    MM_URL,
    VIKUNJA_URL,
    BOT_TOKENS,
    CHANNELS,
    add_history,
    add_dm_history,
)

_THREAD_LOCAL = threading.local()
_HISTORY_LOCK = threading.Lock()
_DM_CHANNEL_LOCK = threading.Lock()
_SEEN_POSTS_LOCK = threading.Lock()

# Cache static DM channel IDs: frozenset({user_id_a, user_id_b}) -> channel_id
_DM_CHANNEL_CACHE: dict[frozenset[str], str] = {}

# Track processed post IDs to prevent duplicate triggers & same-millisecond skips
_SEEN_POST_IDS: set[str] = set()
_MAX_SEEN_POSTS = 2000


def _get_client() -> httpx.Client:
    """Gives each worker thread its own connection pool."""
    if not hasattr(_THREAD_LOCAL, "client"):
        _THREAD_LOCAL.client = httpx.Client(timeout=10.0)
    return _THREAD_LOCAL.client


def mm_headers(bot_name: str) -> dict:
    return {"Authorization": f"Bearer {BOT_TOKENS[bot_name]}"}


def wait_for_services():
    client = _get_client()
    for name, url in [("Mattermost", f"{MM_URL}/api/v4/system/ping"), ("Vikunja", f"{VIKUNJA_URL}/api/v1/info")]:
        while True:
            try:
                if client.get(url, timeout=3.0).status_code == 200:
                    print(f"{name} is ready!", flush=True)
                    break
            except Exception:
                print(f"Waiting for {name}...", flush=True)
                time.sleep(2)


def get_channel_id(slug: str = "standup") -> str:
    return CHANNELS.get(slug) or CHANNELS["standup"]


def post_chat(bot_name: str, channel_id: str, message: str, is_dm: bool = False):
    client = _get_client()
    r = client.post(
        f"{MM_URL}/api/v4/posts",
        headers=mm_headers(bot_name),
        json={"channel_id": channel_id, "message": message},
    )
    r.raise_for_status()

    # Mark our own post ID as seen immediately so pollers never double-process it
    post_id = r.json().get("id")
    if post_id:
        _mark_post_seen(post_id)

    with _HISTORY_LOCK:
        if is_dm:
            add_dm_history(bot_name, f"@{bot_name}", message)
            print(f"[DM -> {bot_name}] {message}", flush=True)
        else:
            add_history(f"@{bot_name}", message)
            print(f"[{bot_name}] {message}", flush=True)


def get_bot_user_map() -> dict:
    """Returns dynamic mapping of {bot_username: mattermost_user_id}."""
    client = _get_client()
    mapping = {}
    for name in BOT_TOKENS:
        r = client.get(f"{MM_URL}/api/v4/users/me", headers=mm_headers(name))
        r.raise_for_status()
        mapping[name] = r.json()["id"]
    return mapping


def _mark_post_seen(post_id: str) -> bool:
    """Atomically checks and records a post_id. Returns True if it was NOT seen before."""
    with _SEEN_POSTS_LOCK:
        if post_id in _SEEN_POST_IDS:
            return False
        if len(_SEEN_POST_IDS) >= _MAX_SEEN_POSTS:
            # Evict oldest half of insertion-ordered set
            for old_id in list(_SEEN_POST_IDS)[: _MAX_SEEN_POSTS // 2]:
                _SEEN_POST_IDS.discard(old_id)
        _SEEN_POST_IDS.add(post_id)
        return True


def get_new_posts(
    channel_id: str,
    bot_name: str,
    bot_user_ids: set,
    after_ts: int,
    allow_bot_mentions: bool = False,
) -> list:
    client = _get_client()
    r = client.get(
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
        # Use `<` instead of `<=` so same-millisecond posts aren't dropped;
        # _mark_post_seen(post_id) guarantees exact-once delivery.
        if post["create_at"] < after_ts:
            continue
        is_human = post["user_id"] not in bot_user_ids
        has_mention = any(f"@{name}" in post["message"].lower() for name in BOT_TOKENS)
        if (is_human or (allow_bot_mentions and has_mention)) and _mark_post_seen(post_id):
            new_posts.append(post)
    return new_posts


def get_dm_channels_for_bot(bot_name: str, bot_user_id: str) -> list:
    """Discovers all Direct Message (type == 'D') channel IDs for a given bot."""
    client = _get_client()
    r = client.get(f"{MM_URL}/api/v4/users/{bot_user_id}/channels", headers=mm_headers(bot_name))
    if r.status_code != 200:
        return []
    return [ch["id"] for ch in r.json() if ch.get("type") == "D"]


def open_bot_to_bot_dm(sender: str, recipient: str, bot_map: dict) -> str:
    """Thread-safely creates/fetches and caches a Direct Message channel between two bots."""
    pair_key = frozenset({bot_map[sender], bot_map[recipient]})
    with _DM_CHANNEL_LOCK:
        if pair_key in _DM_CHANNEL_CACHE:
            return _DM_CHANNEL_CACHE[pair_key]
        client = _get_client()
        r = client.post(
            f"{MM_URL}/api/v4/channels/direct",
            headers=mm_headers(sender),
            json=[bot_map[sender], bot_map[recipient]],
        )
        r.raise_for_status()
        channel_id = r.json()["id"]
        _DM_CHANNEL_CACHE[pair_key] = channel_id
        return channel_id
