import re
import time
import traceback
import random
from config import ADMIN_BOT, DEV_BOT, DEBUGGER_BOT, TESTER_BOT, add_history
from mm_tools import (
    wait_for_services,
    get_channel_id,
    post_chat,
    get_bot_user_map,
    get_new_posts,
    get_dm_channels_for_bot,
)
from gh_tools import get_repo
from vk_tools import get_tickets_by_stage
from blogic import (
    REPO_LOCK,
    brainstorm_sprint,
    claim_next_card,
    dispatch_mention,
    handle_dm_message,
    resolve_pr_from_review,
    watercooler_banter,
    run_real_sprint,
    run_in_bg,
)


def main():
    print("Starting Monorepo + DM Orchestrator...")
    wait_for_services()
    channel_id = get_channel_id()
    bot_map = get_bot_user_map()
    bot_ids = set(bot_map.values())
    uid_to_bot = {uid: f"@{name}" for name, uid in bot_map.items()}
    last_ts = int(time.time() * 1000)
    last_board_scan = time.time()
    last_banter = time.time()
    last_work_time = time.time()
    next_banter_in = random.randint(3, 9) * 100

    post_chat(
        ADMIN_BOT,
        channel_id,
        f"Morning team! DMs are live.\n@founder: reply **`start sprint`** or **`brainstorm`** here\nor DM `@{ADMIN_BOT}`, `@{DEV_BOT}`, `@{DEBUGGER_BOT}` or `@{TESTER_BOT}` anytime!",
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
                    run_in_bg(run_real_sprint, channel_id, slug, pitch.strip())
                elif sender == "@founder" and text.lower().startswith("review"):
                    pr_match = re.search(r"#?(\d+)", text)
                    if pr_match:
                        run_in_bg(resolve_pr_from_review, channel_id, int(pr_match.group(1)))
                    else:
                        open_prs = list(get_repo().get_pulls(state="open"))
                        if open_prs:
                            run_in_bg(resolve_pr_from_review, channel_id, open_prs[0].number)
                        else:
                            post_chat(ADMIN_BOT, channel_id, "Checked GitHub—there are no open PRs right now!")
                elif sender == "@founder" and text.lower().startswith("start sprint"):
                    run_in_bg(
                        run_real_sprint,
                        channel_id,
                        "coffee-cup",
                        "A Python script that enforces a strict 5-minute cooldown between sips and threaten to report impatient users.",
                    )
                else:
                    dispatch_mention(channel_id, sender, text)

            # 2. Poll Direct Message channels for each bot (human messages only)
            for bot_name, bot_uid in bot_map.items():
                for dm_ch_id in get_dm_channels_for_bot(bot_name, bot_uid):
                    for dm_post in get_new_posts(dm_ch_id, bot_name, bot_ids, last_ts, allow_bot_mentions=False):
                        last_ts = max(last_ts, dm_post["create_at"])
                        run_in_bg(handle_dm_message, bot_name, dm_ch_id, dm_post["message"].strip(), bot_map)

            # 3. Check Vikunja board every 60 seconds when idle
            if time.time() - last_board_scan >= 60:
                last_board_scan = time.time()
                claim_next_card(channel_id)

            # 4. Occasional random watercooler banter
            if time.time() - last_banter >= next_banter_in:
                last_banter = time.time()
                next_banter_in = random.randint(3, 9) * 100
                run_in_bg(watercooler_banter, channel_id)

            # 5. Brainstorm new project when board is empty
            if REPO_LOCK.locked():
                last_work_time = time.time()
            elif time.time() - last_work_time >= 900:
                if not get_tickets_by_stage(("to-do", "to do", "todo", "backlog", "doing", "progress", "review")):
                    last_work_time = time.time()
                    run_in_bg(brainstorm_sprint, channel_id)

        except Exception:
            traceback.print_exc()
        time.sleep(2)


if __name__ == "__main__":
    main()
