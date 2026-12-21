import random
import time
import traceback
from types import MappingProxyType
from config import ADMIN_BOT, DEBUGGER_BOT, DEV_BOT, TESTER_BOT, add_history
from gh_tools import ensure_repo_cloned
from mm_tools import (
    get_bot_user_map,
    get_channel_id,
    get_dm_channels_for_bot,
    get_new_posts,
    post_chat,
    wait_for_services,
)
from blogic import (
    ACTIVE_WORK_COUNT,
    brainstorm_sprint,
    claim_next_card,
    dispatch_mention,
    handle_dm_message,
    handle_founder_command,
    recover_orphaned_board_state,
    run_in_bg,
    watercooler_banter,
)


def main():
    print("Starting Monorepo + DM Orchestrator...", flush=True)
    wait_for_services()
    ensure_repo_cloned()  # Clones base repo & prunes any stale /workspace/worktrees on boot

    standup_id = get_channel_id("standup")
    recover_orphaned_board_state(standup_id)  # Re-queues tickets interrupted mid-flight before restart

    bot_map = MappingProxyType(get_bot_user_map())
    bot_ids = frozenset(bot_map.values())
    uid_to_bot = {uid: f"@{name}" for name, uid in bot_map.items()}

    start_ts = int(time.time() * 1000)
    last_ts_by_channel = {standup_id: start_ts}
    dm_channels_cache: dict[str, list[str]] = {}
    last_dm_discovery = 0.0

    last_board_scan = time.time()
    last_banter = time.time()
    last_work_time = time.time()
    next_banter_in = random.randint(3, 9) * 100

    post_chat(
        ADMIN_BOT,
        standup_id,
        f"Morning team! DMs are live.\n@founder: reply **`start sprint`** or **`brainstorm`** here "
        f"(or DM `@{ADMIN_BOT}`, `@{DEV_BOT}`, `@{DEBUGGER_BOT}`, or `@{TESTER_BOT}` anytime)!",
    )

    while True:
        try:
            # 1. Poll #standup channel (human commands + bot-to-bot orders)
            standup_posts = get_new_posts(
                standup_id,
                ADMIN_BOT,
                bot_ids,
                last_ts_by_channel.get(standup_id, start_ts),
                allow_bot_mentions=True,
            )
            if standup_posts:
                last_ts_by_channel[standup_id] = max(
                    last_ts_by_channel.get(standup_id, start_ts),
                    max(p["create_at"] for p in standup_posts),
                )
            for post in standup_posts:
                text = post["message"].strip()
                sender = uid_to_bot.get(post["user_id"], "@founder")

                if sender == "@founder":
                    add_history(sender, text)
                    if handle_founder_command(standup_id, text):
                        continue
                dispatch_mention(standup_id, sender, text)

            # 2. Refresh DM channel list every 30s, then poll each DM channel with its own cursor
            if time.time() - last_dm_discovery >= 30:
                dm_channels_cache = {
                    bot_name: get_dm_channels_for_bot(bot_name, bot_uid)
                    for bot_name, bot_uid in bot_map.items()
                }
                last_dm_discovery = time.time()

            for bot_name, dm_channels in dm_channels_cache.items():
                for dm_ch_id in dm_channels:
                    ch_cursor = last_ts_by_channel.get(dm_ch_id, start_ts)
                    dm_posts = get_new_posts(dm_ch_id, bot_name, bot_ids, ch_cursor, allow_bot_mentions=False)
                    if dm_posts:
                        last_ts_by_channel[dm_ch_id] = max(
                            ch_cursor,
                            max(p["create_at"] for p in dm_posts),
                        )
                    for dm_post in dm_posts:
                        run_in_bg(
                            handle_dm_message,
                            bot_name,
                            dm_ch_id,
                            standup_id,
                            dm_post["message"].strip(),
                            bot_map,
                        )

            # 3. Check Vikunja board in background every 60s
            if time.time() - last_board_scan >= 60:
                last_board_scan = time.time()
                run_in_bg(claim_next_card, standup_id)

            # 4. Occasional random watercooler banter
            if time.time() - last_banter >= next_banter_in:
                last_banter = time.time()
                next_banter_in = random.randint(3, 9) * 100
                run_in_bg(watercooler_banter, standup_id)

            # 5. Brainstorm new project when studio has zero active tasks
            if ACTIVE_WORK_COUNT() > 0:
                last_work_time = time.time()
            elif time.time() - last_work_time >= 900:
                last_work_time = time.time()
                run_in_bg(brainstorm_sprint, standup_id, True)

        except Exception:
            traceback.print_exc()
        time.sleep(2)


if __name__ == "__main__":
    main()
