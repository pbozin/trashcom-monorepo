import re
import time
import traceback
from config import ADMIN_BOT, DEV_BOT, TESTER_BOT, BOT_CONFIGS, add_history
from mm_tools import (
    wait_for_services,
    get_channel_id,
    post_chat,
    get_bot_user_map,
    get_new_posts,
    get_dm_channels_for_bot,
)
from gh_tools import get_repo
from blogic import (
    get_live_studio_context,
    ask_bot,
    claim_next_card,
    handle_dm_message,
    handle_tester_mention,
    handle_developer_mention,
    handle_admin_mention,
    resolve_pr_from_review,
    run_real_sprint,
)


def dispatch_mention(room_id: str, sender: str, msg: str):
    low = msg.lower()
    pr_hit = re.search(r"pr\s*#(\d+)", low)
    if f"@{TESTER_BOT}" in low and pr_hit and sender != f"@{TESTER_BOT}":
        handle_tester_mention(room_id, int(pr_hit.group(1)))
    elif f"@{DEV_BOT}" in low and pr_hit and sender != f"@{DEV_BOT}":
        handle_developer_mention(room_id, int(pr_hit.group(1)), msg)
    elif f"@{ADMIN_BOT}" in low and pr_hit and sender != f"@{ADMIN_BOT}":
        handle_admin_mention(room_id, int(pr_hit.group(1)))
    elif sender == "@founder":
        for bot in BOT_CONFIGS:
            if f"@{bot}" in low:
                post_chat(bot, room_id, ask_bot(bot, f"Founder said: \"{msg}\". Reply in character.", extra_context=get_live_studio_context()))
                break


def main():
    print("Starting Trashcom Monorepo + DM Orchestrator...")
    wait_for_services()
    channel_id = get_channel_id()
    bot_map = get_bot_user_map()
    bot_ids = set(bot_map.values())
    uid_to_bot = {uid: f"@{name}" for name, uid in bot_map.items()}
    last_ts = int(time.time() * 1000)
    last_board_scan = time.time()

    post_chat(
        ADMIN_BOT,
        channel_id,
        f"Morning team! Trashcom monorepo + DMs are live. Founder: reply **`start sprint`** here or DM `@{ADMIN_BOT}`, `@{DEV_BOT}`, or `@{TESTER_BOT}` anytime!",
    )

    while True:
        try:
            # 1. Poll #standup channel (allowing bot-to-bot @mentions)
            for post in get_new_posts(channel_id, ADMIN_BOT, bot_ids, last_ts, allow_bot_mentions=True):
                last_ts = max(last_ts, post["create_at"])
                text = post["message"].strip()
                sender = uid_to_bot.get(post["user_id"], "@founder")
                add_history(sender, text)

                if sender == "@founder" and text.lower().startswith("build "):
                    body = text[6:].strip()
                    raw_slug, pitch = body.split(":", 1) if ":" in body else ("custom-app", body)
                    slug = re.sub(r"[^a-z0-9\-]", "", raw_slug.lower().strip()) or "custom-app"
                    run_real_sprint(channel_id, slug, pitch.strip())
                elif sender == "@founder" and text.lower().startswith("review"):
                    pr_match = re.search(r"#?(\d+)", text)
                    if pr_match:
                        resolve_pr_from_review(channel_id, int(pr_match.group(1)))
                    else:
                        open_prs = list(get_repo().get_pulls(state="open"))
                        if open_prs:
                            resolve_pr_from_review(channel_id, open_prs[0].number)
                        else:
                            post_chat(ADMIN_BOT, channel_id, "Checked GitHub—there are no open PRs right now!")
                elif sender == "@founder" and text.lower().startswith("start"):
                    run_real_sprint(
                        channel_id,
                        "hello-universe",
                        "A Python script main.py with a greet() function that returns 'Hello, Universe!' when run.",
                    )
                else:
                    dispatch_mention(channel_id, sender, text)

            # 2. Poll Direct Message channels for each bot (human messages only)
            for bot_name, bot_uid in bot_map.items():
                for dm_ch_id in get_dm_channels_for_bot(bot_name, bot_uid):
                    for dm_post in get_new_posts(dm_ch_id, bot_name, bot_ids, last_ts, allow_bot_mentions=False):
                        last_ts = max(last_ts, dm_post["create_at"])
                        handle_dm_message(bot_name, dm_ch_id, dm_post["message"].strip(), bot_map)

            # 3. Check Vikunja board every 60 seconds when idle
            if time.time() - last_board_scan >= 60:
                last_board_scan = time.time()
                claim_next_card(channel_id)

        except Exception:
            traceback.print_exc()
        time.sleep(2)


if __name__ == "__main__":
    main()
