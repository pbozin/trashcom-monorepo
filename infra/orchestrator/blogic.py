import os
import re
import json
import httpx
import time
import threading
import random
import traceback
from github import Github, Auth
from config import (
    OLLAMA_URL,
    MODEL,
    CODER_OLLAMA_URL,
    CODER_MODEL,
    ADMIN_BOT,
    TESTER_BOT,
    DEV_BOT,
    DEBUGGER_BOT,
    GITHUB_TOKEN,
    GITHUB_REPO,
    REPO_DIR,
    SYSTEM_CHAT,
    SYSTEM_CODER,
    BOT_CONFIGS,
    shared_history,
    dm_histories,
    add_dm_history,
    get_bot_by_role,
)
from mm_tools import post_chat, open_bot_to_bot_dm, get_channel_id
from vk_tools import (
    create_ticket,
    update_ticket,
    close_ticket,
    link_blocking_ticket,
    move_ticket_to_column,
    add_ticket_comment,
    get_ticket_comments,
    get_board_summary,
    get_project_tasks,
    get_tickets_by_stage,
    close_tickets_for_project,
)
from gh_tools import (
    get_latest_qa_feedback,
    apply_and_push_files,
    get_pr_feedback,
    get_git_summary,
    get_latest_pr_feedback,
    infer_project_dir_from_pr,
    read_project_files,
    prepare_branch,
    ensure_repo_cloned,
    create_pr,
    comment_on_pr,
    run_pytest,
    get_repo,
    merge_pr_and_sync_main,
)

pr_attempts = {}

DISPATCHED_TICKETS = set()
BOARD_LOCK = threading.Lock()
REPO_LOCK = threading.Lock()
TASK_LOCK = threading.Lock()
ACTIVE_TASKS = set()
CURRENT_DEV_TASK = ""

STATUS_KEYWORDS = ("ticket", "pr", "board", "status", "sprint", "git", "branch", "block", "test", "code", "project")


def try_acquire_task(task_key: tuple) -> bool:
    with TASK_LOCK:
        if task_key in ACTIVE_TASKS:
            return False
        ACTIVE_TASKS.add(task_key)
        return True


def release_task(task_key: tuple):
    with TASK_LOCK:
        ACTIVE_TASKS.discard(task_key)


def run_in_bg(fn, *args, **kwargs):
    """Runs heavy repo/LLM tasks in a daemon thread so #standup & DMs stay responsive."""
    def _runner():
        try:
            fn(*args, **kwargs)
        except Exception:
            traceback.print_exc()

    threading.Thread(target=_runner, daemon=True).start()


BANTER_TOPICS = [
    "Complain subtly about the strict 5-minute coffee sip limit in the breakroom.",
    "Make an overly optimistic corporate buzzword remark about team velocity and synergy.",
    "Joke about legacy technical debt or a suspiciously flaky unit test.",
    "Comment on how warm the server room is getting during sprint crunch.",
    "Tell a comical story in 2-3 sentences, or a witty philosophical joke.",
]


def build_ticket_context(ticket_id: int | None) -> str:
    """Returns ONLY the target ticket's spec and latest @chan debugger instructions (if any)."""
    if not ticket_id:
        return ""
    ticket = next((t for t in get_project_tasks() if t["id"] == ticket_id), None)
    if not ticket:
        return ""
    desc = ticket.get("description", "")
    # If @chan debugged this ticket, keep the original spec + ONLY the latest Debugger Fix Instructions block
    if "### Debugger Fix Instructions" in desc:
        base_spec, *diag_blocks = desc.split("### Debugger Fix Instructions")
        latest_diag = "### Debugger Fix Instructions" + diag_blocks[-1]
        desc = f"{base_spec.strip()}\n\n{latest_diag.strip()}"
    return f"Vikunja Ticket #{ticket_id}: {ticket.get('title', '')}\n{desc}"


def handle_founder_command(standup_channel_id: str, text: str, reply_channel_id: str | None = None, responder_bot: str = ADMIN_BOT) -> bool:
    """Executes @founder slash/text commands from either #standup or a DM, routing team orders to #standup."""
    low = text.lower().strip()
    target_reply_ch = reply_channel_id or standup_channel_id
    is_dm = target_reply_ch != standup_channel_id

    if low.startswith("build "):
        body = text[6:].strip()
        raw_slug, pitch = body.split(":", 1) if ":" in body else ("custom-app", body)
        slug = re.sub(r"[^a-z0-9\-]", "", raw_slug.lower().strip()) or "custom-app"
        if is_dm:
            post_chat(responder_bot, target_reply_ch, f"On it! Spinning up sprint `{slug}` and posting the kickoff order in #standup.", is_dm=True)
        run_in_bg(run_real_sprint, standup_channel_id, slug, pitch.strip())
        return True

    if low.startswith("start sprint"):
        if is_dm:
            post_chat(responder_bot, target_reply_ch, "Copy that—kicking off the `coffee-cup` sprint and assigning the first ticket in #standup.", is_dm=True)
        run_in_bg(
            run_real_sprint,
            standup_channel_id,
            "coffee-cup",
            "A Python script that enforces a strict 5-minute cooldown between sips and threatens to report impatient users.",
        )
        return True

    if "brainstorm" in low:
        if is_dm:
            post_chat(responder_bot, target_reply_ch, "Brainstorming a fresh project now—I'll post the pitch and ticket orders in #standup.", is_dm=True)
        run_in_bg(brainstorm_sprint, standup_channel_id)
        return True

    if low.startswith("review"):
        pr_match = re.search(r"#?(\d+)", text)
        if pr_match:
            pr_num = int(pr_match.group(1))
        else:
            open_prs = list(get_repo().get_pulls(state="open"))
            if not open_prs:
                post_chat(responder_bot, target_reply_ch, "Checked GitHub—there are no open PRs right now!", is_dm=is_dm)
                return True
            pr_num = open_prs[0].number

        if is_dm:
            post_chat(responder_bot, target_reply_ch, f"Pulling your GitHub review on PR #{pr_num} and coordinating the fix in #standup.", is_dm=True)
        run_in_bg(resolve_pr_from_review, standup_channel_id, pr_num)
        return True

    return False


def watercooler_banter(channel_id: str):
    """Triggers a safe 2-message office banter exchange on the non-GPU chat model."""
    bots = list(BOT_CONFIGS.keys())
    if len(bots) < 2:
        return

    b1, b2 = random.sample(bots, 2)
    topic = random.choice(BANTER_TOPICS)
    if CURRENT_DEV_TASK:
        topic = random.choice(BANTER_TOPICS + [
            f"Make a light remark about sprint crunch while {DEV_BOT} is coding.",
        ])

    msg1 = ask_bot(
        b1,
        f"You are {b1}. Say something brief to {b2} in #standup (do NOT address yourself). "
        f"Topic: {topic} (1 short and witty sentence, NO code blocks, do NOT use @ or # symbols).",
        include_history=False,
    )
    msg1 = re.sub(r"[@#]", "", msg1).strip()
    post_chat(b1, channel_id, msg1)

    msg2 = ask_bot(
        b2,
        f"{b1} just said in #standup: \"{msg1}\". Reply briefly in character "
        f"(1 short and witty sentence, NO code blocks, do NOT use @ or # symbols).",
        include_history=False,
    )
    msg2 = re.sub(r"[@#]", "", msg2).strip()
    post_chat(b2, channel_id, msg2)


def get_live_studio_context() -> str:
    parts = [get_board_summary(), get_git_summary()]
    if CURRENT_DEV_TASK:
        parts.append(f"Live Worker Status (@{DEV_BOT}): {CURRENT_DEV_TASK}")
    return "\n".join(p for p in parts if p)


def extract_json(raw_text: str) -> dict:
    """Extracts the primary JSON object from LLM output without merging stray blocks."""
    cleaned = re.sub(r"```(?:json)?", "", raw_text).replace("```", "").strip()
    decoder = json.JSONDecoder(strict=False)
    idx = 0

    while idx < len(cleaned):
        start = cleaned.find("{", idx)
        if start == -1:
            break
        try:
            obj, _ = decoder.raw_decode(cleaned, start)
            if isinstance(obj, dict) and obj:
                return obj
        except json.JSONDecodeError:
            pass
        idx = start + 1

    raise ValueError(f"Could not parse valid JSON from model output:\n{raw_text[:300]}")


def ask_bot(
    bot_name: str,
    instruction: str,
    code_only: bool = False,
    extra_context: str = "",
    use_coder: bool = False,
    coder_plaintext: bool = False,
    include_history: bool = True,
    is_dm: bool = False,
) -> str:
    transcript = "" if (use_coder or code_only or not include_history or is_dm) else "\n".join(shared_history[-10:])
    context_block = f"\nLive studio state:\n{extra_context}\n" if extra_context else ""

    if use_coder or code_only:
        chat_guard = ""
    elif is_dm:
        chat_guard = "\n(Reply naturally as a helpful teammate in a Direct Message. Use as much detail or code examples as helpful.)"
    else:
        chat_guard = "\n(Reply in 1-2 short conversational sentences ONLY. Never output code blocks.)"

    history_section = f"Recent #standup chat history:\n{transcript}\n" if transcript else ""
    prompt = (
        f"{history_section}"
        f"{context_block}\n"
        f"You are @{bot_name}. Current task/message for you:\n{instruction}{chat_guard}"
    )

    target_url = CODER_OLLAMA_URL if use_coder else OLLAMA_URL
    target_model = CODER_MODEL if use_coder else MODEL
    is_json_code = (use_coder or code_only) and not coder_plaintext
    system_prompt = SYSTEM_CODER[bot_name] if (use_coder or code_only) else SYSTEM_CHAT[bot_name]

    bot_cfg = BOT_CONFIGS.get(bot_name, {})
    temp = (
        bot_cfg.get("coder_temperature", 0.2)
        if use_coder
        else bot_cfg.get("temperature", 0.6)
    )

    payload = {
        "model": target_model,
        "system": system_prompt,
        "prompt": prompt,
        "stream": False,
        "think": False,
        "keep_alive": -1,
        "options": {
            "temperature": float(temp),
            "repeat_penalty": 1.15,
            "repeat_last_n": 128,
        },
    }
    if use_coder and not coder_plaintext:
        payload["format"] = "json"

    r = httpx.post(f"{target_url}/api/generate", json=payload, timeout=3600.0)
    r.raise_for_status()
    reply = r.json()["response"].strip()
    if code_only:
        reply = reply.replace("```python", "").replace("```", "").strip()
    elif not use_coder:
        reply = reply.strip('"').strip("'").strip()
    return reply


def brainstorm_sprint(channel_id: str, auto_idle: bool = False):
    """Admin inspects existing projects, invents a fresh Python CLI app, and kicks off a sprint."""
    if REPO_LOCK.locked():
        post_chat(ADMIN_BOT, channel_id, "We already have a sprint in progress—will brainstorm once the board clears!")
        return

    if auto_idle:
        if get_tickets_by_stage(("to-do", "to do", "todo", "backlog", "doing", "progress", "review")):
            return

    projects_root = os.path.join(REPO_DIR, "projects")
    existing = sorted(os.listdir(projects_root)) if os.path.exists(projects_root) else []

    DOMAINS = [
        "passive-aggressive Slack/email etiquette",
        "over-engineered developer productivity metrics",
        "suspiciously strict breakroom appliance quotas",
        "enterprise agile ceremony & Jira theater",
        "on-call incident panic & blame routing",
        "pointless microservice & cloud cost justification",
        "unrealistic product manager scope creep",
        "code review nitpicking & bikeshedding",
        "legacy monolith archaeology & tech debt",
        "open-office noise & calendar tetris",
    ]
    MECHANICS = [
        "a text analyzer / linter that scores input text and rewrites it",
        "a deterministic risk/severity calculator with sarcastic tier verdicts",
        "a rule-engine validator that rejects valid inputs on absurd technicalities",
        "a randomized translator that converts plain English into corporate/technical jargon",
        "a simulator that models cascading delays from small inputs",
        "a compliance auditor that flags minor habits as severe policy violations",
    ]
    seed_domain = random.choice(DOMAINS)
    seed_mechanic = random.choice(MECHANICS)

    idea_prompt = (
        f"Existing projects in `projects/` (DO NOT reuse any of these names or concepts): {existing}\n"
        f"Invent ONE completely original, small, self-contained Python CLI utility (standard library only).\n"
        f"- Satirical domain: {seed_domain}\n"
        f"- Tool mechanic: {seed_mechanic}\n\n"
        f"Reply in plain text using ONLY these two lines (no JSON, no markdown fences):\n"
        f"SLUG: kebab-case-name\n"
        f"PITCH: 2-3 concrete sentences describing inputs, deterministic rules, and CLI output."
    )
    raw = ask_bot(ADMIN_BOT, idea_prompt, use_coder=True, coder_plaintext=True)

    slug_m = re.search(r"^SLUG:\s*([a-z0-9\-]+)", raw, re.IGNORECASE | re.MULTILINE)
    pitch_m = re.search(r"^PITCH:\s*(.+)", raw, re.IGNORECASE | re.MULTILINE | re.DOTALL)
    slug = re.sub(r"[^a-z0-9\-]", "", slug_m.group(1).lower().strip()) if slug_m else ""
    pitch = pitch_m.group(1).strip() if pitch_m else ""

    if not slug or not pitch or slug in existing:
        slug = f"tool-{int(time.time()) % 10000}"
        pitch = "A Python CLI tool that calculates how many hours were wasted in status meetings and prints a sarcastic productivity score."

    idea_note = ask_bot(
        ADMIN_BOT,
        f"Announce in 1-2 short sentences (NO code blocks, do NOT use @ or # symbols) that you just brainstormed a new product `{slug}`: {pitch}, and you're spinning up the sprint tickets now!",
        use_coder=True,
        coder_plaintext=True,
    )
    idea_note = re.sub(r"[@#]", "", idea_note).strip()
    post_chat(ADMIN_BOT, channel_id, idea_note)

    run_real_sprint(channel_id, slug, pitch)


def devel_apply_code(project_rel_dir: str, branch_name: str, prompt: str, retry_hint: str, commit_msg: str) -> bool:
    """Helper for Developer bot to generate code JSON, write files, nudge once on error/no-op, and push."""
    project_abs_dir = os.path.join(REPO_DIR, project_rel_dir)
    error_reason = ""

    try:
        fixed_files = extract_json(ask_bot(DEV_BOT, prompt, use_coder=True))
        ok, error_reason = apply_and_push_files(project_rel_dir, fixed_files, branch_name, commit_msg)
        if ok:
            return True
    except (json.JSONDecodeError, ValueError) as e:
        error_reason = f"Malformed JSON output: {e}"

    retry_prompt = (
        f"Previous attempt failed: {error_reason}\n"
        f"{retry_hint}\n"
        f"Current files:\n{read_project_files(project_abs_dir)}\n\n"
        f"Return ONLY valid JSON using bare filenames (e.g. {{\"main.py\": \"...\", \"test_main.py\": \"...\"}})."
    )
    try:
        fixed_files = extract_json(ask_bot(DEV_BOT, retry_prompt, use_coder=True))
        ok, _ = apply_and_push_files(project_rel_dir, fixed_files, branch_name, commit_msg)
        return ok
    except (json.JSONDecodeError, ValueError) as e:
        print(f"[devel_apply_code] Retry failed: {e}")
        return False


def handle_dm_message(bot_name: str, dm_channel_id: str, standup_channel_id: str, user_text: str, bot_map: dict):
    add_dm_history(bot_name, "Founder", user_text)

    if handle_founder_command(standup_channel_id, user_text, reply_channel_id=dm_channel_id, responder_bot=bot_name):
        return

    needs_state = any(re.search(rf"\b{re.escape(k)}\w*", user_text, re.IGNORECASE) for k in STATUS_KEYWORDS)
    live_state = get_live_studio_context() if needs_state else ""
    dm_transcript = "\n".join(dm_histories[bot_name][-20:])

    teammates = [f"@{name}" for name in BOT_CONFIGS if name != bot_name]
    names_pattern = "|".join(re.escape(name) for name in BOT_CONFIGS)
    dm_regex = rf"\[DM\s+@?({names_pattern}):\s*(.+?)\]"

    state_hint = (
        "Use the 'Live studio state' below to answer the Founder's question accurately.\n"
        if live_state
        else ""
    )
    instruction = (
        f"You are in a Direct Message with the Founder. Have a natural, helpful conversation in character.\n"
        f"{state_hint}"
        f"Only if the Founder explicitly asks you to ping another teammate ({', '.join(teammates)}), "
        f"append [DM @teammate: message] at the very end.\n\n"
        f"Direct Message history:\n{dm_transcript}\n\n"
        f"Reply to the Founder:"
    )
    reply = ask_bot(bot_name, instruction, extra_context=live_state, is_dm=True)
    reply = re.sub(r"^\[?@?" + re.escape(bot_name) + r"\]?:\s*", "", reply, flags=re.IGNORECASE).strip()

    match = re.search(dm_regex, reply, flags=re.IGNORECASE)
    clean_reply = re.sub(rf"\[DM\s+@?({names_pattern}):\s*.+?\]", "", reply, flags=re.IGNORECASE).strip()
    post_chat(bot_name, dm_channel_id, clean_reply, is_dm=True)

    if match:
        target_bot = match.group(1).lower()
        delegated_msg = match.group(2).strip()
        if target_bot != bot_name and target_bot in bot_map:
            b2b_channel = open_bot_to_bot_dm(bot_name, target_bot, bot_map)
            post_chat(bot_name, b2b_channel, delegated_msg, is_dm=True)

            target_reply = ask_bot(
                target_bot,
                f"Your teammate @{bot_name} just DMed you: \"{delegated_msg}\". Reply naturally in character.",
                extra_context=live_state,
                is_dm=True,
            )
            target_reply = re.sub(r"^\[?@?" + re.escape(target_bot) + r"\]?:\s*", "", target_reply, flags=re.IGNORECASE).strip()
            post_chat(target_bot, b2b_channel, target_reply, is_dm=True)

            followup = ask_bot(
                bot_name,
                f"You just DMed @{target_bot} (\"{delegated_msg}\") and they replied: \"{target_reply}\". Share what they said with the Founder.",
                extra_context=live_state,
                is_dm=True,
            )
            followup = re.sub(r"^\[?@?" + re.escape(bot_name) + r"\]?:\s*", "", followup, flags=re.IGNORECASE).strip()
            post_chat(bot_name, dm_channel_id, followup, is_dm=True)


def _extract_ticket_id(pr) -> int | None:
    """Extracts Vikunja Ticket #ID from PR body, title, or branch name."""
    if isinstance(pr, int):
        return None
    text = f"{pr.body or ''}\n{pr.title or ''}"
    match = re.search(r"Ticket\s*#(\d+)", text, re.IGNORECASE)
    if match:
        return int(match.group(1))
    branch_match = re.search(r"-t(\d+)\b", pr.head.ref)
    return int(branch_match.group(1)) if branch_match else None


def resolve_pr_from_review(channel_id: str, pr_number: int):
    """Reads Founder's GitHub PR review, directs developer to fix, and pings tester."""
    global CURRENT_DEV_TASK
    with REPO_LOCK:
        CURRENT_DEV_TASK = f"Applying review feedback on PR #{pr_number}"
        try:
            repo = get_repo()
            pr = repo.get_pull(pr_number)

            if pr.state != "open":
                post_chat(ADMIN_BOT, channel_id, f"PR #{pr_number} is already `{pr.state}`—nothing to fix!")
                return

            feedback = get_pr_feedback(repo, pr_number)
            branch_name = pr.head.ref
            project_rel_dir = infer_project_dir_from_pr(pr)
            project_abs_dir = os.path.join(REPO_DIR, project_rel_dir)

            # 1. Admin reads the review and briefs Developer (without @mentioning DEV_BOT so it doesn't double-trigger)
            summary = ask_bot(
                ADMIN_BOT,
                f"You read the review on PR #{pr_number}:\n{feedback}\n\n"
                f"Summarize in 1-2 short sentences (NO code blocks, do NOT @mention anyone) that {DEV_BOT} is pushing the fix now.",
                use_coder=True,
                coder_plaintext=True,
            )
            summary = re.sub(r"@(\w+)", r"\1", summary)
            post_chat(ADMIN_BOT, channel_id, summary)

            # 2. Check out PR branch and have Developer push the review fix

            # move ticket to Doing and announces in #standup
            ticket_id = _extract_ticket_id(pr)
            if ticket_id:
                move_ticket_to_column(ticket_id, ("doing", "progress"))

            prepare_branch(branch_name, from_main=False)
            fix_prompt = (
                f"Review on GitHub PR #{pr_number}:\n{feedback}\n\n"
                f"Current files in `{project_rel_dir}/`:\n{read_project_files(project_abs_dir)}\n\n"
                f"Apply all requested changes and return ONLY a valid JSON object mapping filenames to file contents."
            )
            devel_apply_code(
                project_rel_dir,
                branch_name,
                fix_prompt,
                retry_hint=f"You MUST modify files in `{project_rel_dir}/` to address: {feedback}",
                commit_msg=f"fix: address review on PR #{pr_number}",
            )

            # 3. Hand off to Tester in #standup so handle_tester_mention() triggers on next poll
            if ticket_id:
                move_ticket_to_column(ticket_id, ("review", "qa", "testing"))
            pr_attempts.pop(pr_number, None)
            handoff = ask_bot(
                DEV_BOT,
                f"Tell @{TESTER_BOT} you pushed the review fix on PR #{pr_number}. "
                f"Reply in 1-2 short sentences (NO code blocks) asking to run pytest.",
                use_coder=True,
                coder_plaintext=True,
            )
            if f"@{TESTER_BOT}" not in handoff.lower():
                handoff = f"@{TESTER_BOT} {handoff}"
            if f"#{pr_number}" not in handoff:
                handoff = f"{handoff} (PR #{pr_number})"
            post_chat(DEV_BOT, channel_id, handoff)
        finally:
            CURRENT_DEV_TASK = ""


def post_pr_and_ticket_note(pr, ticket_id: int | None, note: str):
    """Posts identical diagnostic/review notes to both GitHub PR comments and Vikunja ticket comments."""
    if pr is not None:
        try:
            comment_on_pr(pr, note)
        except Exception as e:
            print(f"[github] Failed to comment on PR #{pr.number}: {e}")
    if ticket_id:
        try:
            add_ticket_comment(ticket_id, note)
        except Exception as e:
            print(f"[vikunja] Failed to comment on Ticket #{ticket_id}: {e}")


def handle_tester_mention(channel_id: str, pr_number: int):
    """Tester runs pytest and moves ticket to Done, To-Do (for Dave), or Blocking (and pings Chan)."""
    task_key = ("test_pr", pr_number)
    if not try_acquire_task(task_key):
        return
    try:
        with REPO_LOCK:
            repo = get_repo()
            pr = repo.get_pull(pr_number)

            if pr.state != "open":
                post_chat(TESTER_BOT, channel_id, f"PR #{pr_number} is already `{pr.state}`—skipping test run.")
                return

            project_rel_dir = infer_project_dir_from_pr(pr)
            ticket_id = _extract_ticket_id(pr)
            prepare_branch(pr.head.ref, from_main=False)

            attempt = pr_attempts.get(pr_number, 0) + 1
            pr_attempts[pr_number] = attempt

            ack = ask_bot(
                TESTER_BOT,
                f"Write 1 short sentence (NO code blocks, do NOT use @ or # symbols) saying you checked out "
                f"PR #{pr_number} and are running pylint and pytest (attempt {attempt}/3).",
                use_coder=True,
                coder_plaintext=True,
            )
            ack = re.sub(r"[@#]", "", ack).strip()
            post_chat(TESTER_BOT, channel_id, ack)

            passed, test_output = run_pytest(project_rel_dir)
            reviews_ch = get_channel_id("code-reviews")
            alerts_ch = get_channel_id("alerts")

            if passed:
                pr_attempts.pop(pr_number, None)
                if ticket_id:
                    move_ticket_to_column(ticket_id, ("done", "complete"))

                post_chat(
                    TESTER_BOT,
                    reviews_ch,
                    f"**QA PASSED** on PR #{pr_number} (Ticket #{ticket_id or '?'}, attempt {attempt}/3).\n```text\n{test_output[-1000:]}\n```",
                )

                quip = ask_bot(
                    TESTER_BOT,
                    f"All pytest tests PASSED on attempt {attempt}/3! "
                    f"Write 1 short witty remark (NO code blocks, do NOT use @ or # symbols).",
                    use_coder=True,
                    coder_plaintext=True,
                )
                quip = re.sub(r"[@#]", "", quip).strip()
                t_str = f"Ticket #{ticket_id}" if ticket_id else "the ticket"
                signoff = f"@{ADMIN_BOT} {quip} Moved {t_str} to Done—ready to merge PR #{pr_number}."
                post_chat(TESTER_BOT, channel_id, signoff)
                return

            if attempt < 3:
                if ticket_id:
                    move_ticket_to_column(ticket_id, ("to-do", "to do", "todo", "backlog"))

                reason = ask_bot(
                    TESTER_BOT,
                    f"Pytest FAILED:\n{test_output[-1500:]}\n"
                    f"Summarize the exact failure in 1 short sentence (NO code blocks, do NOT use @ or # symbols, do NOT mention ticket or PR numbers).",
                    use_coder=True,
                    coder_plaintext=True,
                )
                reason = re.sub(r"[@#]", "", reason).strip()
                t_str = f"Ticket #{ticket_id}" if ticket_id else "the ticket"
                summary = f"@{DEV_BOT} {reason} Moved {t_str} back to To-Do—please fix PR #{pr_number}."

                note = f"### QA Failure (Attempt {attempt}/3 by @{TESTER_BOT})\n{summary}\n\n```text\n{test_output[-1800:]}\n```"
                post_pr_and_ticket_note(pr, ticket_id, note)
                post_chat(TESTER_BOT, reviews_ch, f"**PR #{pr_number}** — {note}")
                post_chat(TESTER_BOT, channel_id, summary)
            else:
                pr_attempts.pop(pr_number, None)
                diag = (
                    f"### QA / Dev Blocker Report (PR #{pr_number} on `{pr.head.ref}`)\n"
                    f"**Status:** Auto-closed PR #{pr_number} after 3 failed attempts.\n"
                    f"**Instructions for Debugger (`@{DEBUGGER_BOT}`):** Inspect the failing assertion or syntax error below, "
                    f"review `projects/{project_rel_dir.split('/')[-1]}/` on `main` (or branch `{pr.head.ref}`), "
                    f"and propose a root-cause fix before moving back to `To-Do`.\n\n"
                    f"```text\n{test_output[-1500:]}\n```"
                )
                post_pr_and_ticket_note(pr, ticket_id, diag)
                post_chat(TESTER_BOT, alerts_ch, diag)
                pr.edit(state="closed")
                if ticket_id:
                    move_ticket_to_column(ticket_id, ("blocking", "blocked"))
                post_chat(
                    TESTER_BOT,
                    channel_id,
                    f"@{DEBUGGER_BOT} Ticket #{ticket_id or '?'} is now in **Blocking** after PR #{pr_number} failed QA 3 times (full traceback posted in #alerts)—please run root-cause analysis and re-queue it!",
                )
    finally:
        release_task(task_key)


def handle_developer_mention(channel_id: str, pr_number: int, trigger_text: str):
    global CURRENT_DEV_TASK
    with REPO_LOCK:
        CURRENT_DEV_TASK = f"Actively writing/fixing code for PR #{pr_number}"
        try:
            repo = get_repo()
            pr = repo.get_pull(pr_number)
            if pr.state != "open":
                post_chat(DEV_BOT, channel_id, f"PR #{pr_number} is already `{pr.state}`—nothing to fix.")
                return

            rel_dir = infer_project_dir_from_pr(pr)
            abs_dir = os.path.join(REPO_DIR, rel_dir)
            prepare_branch(pr.head.ref, from_main=False)

            # 1. Move ticket to Doing and announce in #standup
            tid = _extract_ticket_id(pr)
            if tid:
                move_ticket_to_column(tid, ("doing", "progress"))

            ack = ask_bot(
                DEV_BOT,
                f"Write 1 short sentence (NO code blocks, do NOT use @ or # symbols) saying you are diving into "
                f"the fixes for PR #{pr_number} now.",
                use_coder=True,
                coder_plaintext=True,
            )
            ack = re.sub(r"[@#]", "", ack).strip()
            post_chat(DEV_BOT, channel_id, ack)

            ticket_ctx = build_ticket_context(tid)
            qa_feedback = get_latest_qa_feedback(repo, pr_number) or trigger_text
            prompt = (
                f"{ticket_ctx}\n\n"
                f"Latest QA report on PR #{pr_number}:\n{qa_feedback}\n\n"
                f"Current files in `{rel_dir}/`:\n{read_project_files(abs_dir)}\n\n"
                f"Fix the reported issue while preserving passing tests and acceptance criteria. "
                f'Return ONLY valid JSON: {{"main.py": "...", "test_main.py": "..."}}'
            )
            pushed = devel_apply_code(
                rel_dir,
                pr.head.ref,
                prompt,
                f"Fix PR #{pr_number}: {qa_feedback[:500]}",
                f"fix: resolve issues on PR #{pr_number}",
            )

            if pushed:
                tid = _extract_ticket_id(pr)
                if tid:
                    move_ticket_to_column(tid, ("review", "qa", "testing"))
                reply = ask_bot(
                            DEV_BOT,
                            f"Tell @{TESTER_BOT} you pushed fixes to PR #{pr_number}. Reply in 1-2 short sentences (NO code blocks).",
                            use_coder=True,
                            coder_plaintext=True,
                        )
                if f"@{TESTER_BOT}" not in reply.lower():
                    reply = f"@{TESTER_BOT} {reply}"
                if f"#{pr_number}" not in reply:
                    reply = f"{reply} (PR #{pr_number})"
                post_chat(DEV_BOT, channel_id, reply)
            else:
                pr_attempts.pop(pr_number, None)
                tid = _extract_ticket_id(pr)
                diag = (
                    f"### Dev Blocker Report (PR #{pr_number} on `{pr.head.ref}`)\n"
                    f"**Status:** Auto-closed PR #{pr_number} because `{DEV_BOT}` returned no valid file changes.\n"
                    f"**Trigger / Feedback:** {trigger_text}"
                )
                post_pr_and_ticket_note(pr, tid, diag)
                pr.edit(state="closed")
                if tid:
                    move_ticket_to_column(tid, ("blocking", "blocked"))
                    ticket = next((t for t in get_project_tasks() if t["id"] == tid), None)
                    if ticket and "Debugger Fix Instructions" not in ticket.get("description", ""):
                        run_in_bg(debug_blocking_ticket, channel_id, tid)
                post_chat(
                    ADMIN_BOT,
                    channel_id,
                    f"@founder Blocker alert: {DEV_BOT} could not generate changes for PR #{pr_number}—closed PR and moved Ticket #{tid or '?'} to **Blocking**.",
                )
        finally:
            CURRENT_DEV_TASK = ""


def debug_blocking_ticket(channel_id: str, ticket_id: int):
    """Debugger (@chan) reads blocker comments + project files, diagnoses root cause, and re-queues ticket."""
    if not DEBUGGER_BOT:
        post_chat(ADMIN_BOT, channel_id, "No debugger bot configured in bots.yaml!")
        return

    task_key = ("debug_ticket", ticket_id)
    if not try_acquire_task(task_key):
        return

    try:
        with REPO_LOCK:
            ticket = next((t for t in get_project_tasks() if t["id"] == ticket_id), None)
            if not ticket:
                post_chat(DEBUGGER_BOT, channel_id, f"Could not find Ticket #{ticket_id} on Vikunja.")
                return

            title = ticket.get("title", "")
            desc = ticket.get("description", "")
            if "Debugger Fix Instructions" in desc:
                post_chat(DEBUGGER_BOT, channel_id, f"@founder Ticket #{ticket_id} already went through debugging once and is still blocked—leaving in **Blocking** for your review.")
                return

            post_chat(DEBUGGER_BOT, channel_id, f"Inspecting the blocker logs and code for Ticket #{ticket_id} now.")

            comments = get_ticket_comments(ticket_id)
            latest_comment = comments.split("\n\n---\n")[-1] if comments else "(No comments yet)"
            slug_match = re.search(r"\[([a-z0-9\-]+)\]", title.lower())
            project_slug = slug_match.group(1) if slug_match else "custom-app"
            project_abs_dir = os.path.join(REPO_DIR, "projects", project_slug)

            pr_ref = re.search(r"PR\s*#(\d+)", latest_comment)
            pr_obj = get_repo().get_pull(int(pr_ref.group(1))) if pr_ref else None
            if pr_obj:
                prepare_branch(pr_obj.head.ref, from_main=False)
            else:
                prepare_branch("main", from_main=True)
            code_snapshot = read_project_files(project_abs_dir)[:6000]

            diag_prompt = (
                f"Analyze blocked Vikunja Ticket #{ticket_id}: {title}\n"
                f"Original Spec:\n{desc}\n\n"
                f"Blocker & Test Comments:\n{latest_comment}\n\n"
                f"Current files in `projects/{project_slug}/`:\n{code_snapshot}\n\n"
                f"Identify the exact root cause of why the previous PR failed `pylint -E` / `pytest` or failed to produce changes, "
                f"and provide 2-4 concise, concrete fix steps for {DEV_BOT}.\n"
                f'Return ONLY valid JSON: {{"root_cause": "1-2 sentence explanation", "fix_instructions": ["Step 1...", "Step 2..."]}}'
            )
            raw_diag = ask_bot(DEBUGGER_BOT, diag_prompt, use_coder=True)
            try:
                parsed = extract_json(raw_diag)
                rc = str(parsed.get("root_cause", raw_diag)).strip()
                steps = "\n".join(f"- {s}" for s in parsed.get("fix_instructions", []))
                root_cause = f"**Root Cause:** {rc}\n\n**Fix Instructions:**\n{steps}" if steps else rc
            except Exception:
                rc = raw_diag.strip()
                root_cause = rc

            post_pr_and_ticket_note(pr_obj, ticket_id, f"### Root-Cause Analysis by @{DEBUGGER_BOT}\n{root_cause}")

            updated_desc = f"{desc}\n\n---\n### Debugger Fix Instructions (@{DEBUGGER_BOT})\n{root_cause}"
            update_ticket(ticket_id, title, updated_desc, done=False)
            DISPATCHED_TICKETS.discard(ticket_id)
            move_ticket_to_column(ticket_id, ("to-do", "to do", "todo", "backlog"))

            short_rc = re.sub(r"[@#]", "", rc).splitlines()[0][:240]
            post_chat(
                DEBUGGER_BOT,
                channel_id,
                f"{short_rc} Left fix instructions on Ticket #{ticket_id} and moved it back to To-Do.",
            )
    finally:
        release_task(task_key)


def dispatch_mention(room_id: str, sender: str, msg: str):
    low = msg.lower()
    if "blocker alert" in low:
        return
    ticket_hit = re.search(r"ticket\s*#(\d+)", low)
    pr_hit = re.search(r"pr\s*#(\d+)", low)

    if f"@{DEV_BOT}" in low and pr_hit and sender != f"@{DEV_BOT}":
        run_in_bg(handle_developer_mention, room_id, int(pr_hit.group(1)), msg)
    elif f"@{DEV_BOT}" in low and ticket_hit and sender != f"@{DEV_BOT}":
        run_in_bg(start_ticket_work, room_id, int(ticket_hit.group(1)))
    elif f"@{TESTER_BOT}" in low and pr_hit and sender != f"@{TESTER_BOT}":
        run_in_bg(handle_tester_mention, room_id, int(pr_hit.group(1)))
    elif f"@{ADMIN_BOT}" in low and pr_hit and sender != f"@{ADMIN_BOT}":
        run_in_bg(handle_admin_mention, room_id, int(pr_hit.group(1)))
    elif f"@{DEBUGGER_BOT}" in low and ticket_hit and sender != f"@{DEBUGGER_BOT}":
        run_in_bg(debug_blocking_ticket, room_id, int(ticket_hit.group(1)))
    elif sender == "@founder":
        if any(tag in low for tag in ("@all", "@channel", "@here")):
            run_in_bg(
                lambda: post_chat(
                    ADMIN_BOT,
                    room_id,
                    ask_bot(ADMIN_BOT, f"Founder addressed the whole team (@all): \"{msg}\". Reply on behalf of the team in character.", extra_context=get_live_studio_context()),
                )
            )
            return
        for bot in BOT_CONFIGS:
            if f"@{bot}" in low:
                run_in_bg(
                    lambda b=bot: post_chat(
                        b,
                        room_id,
                        ask_bot(b, f"Founder said: \"{msg}\". Reply in character.", extra_context=get_live_studio_context()),
                    )
                )
                break


def handle_admin_mention(channel_id: str, pr_number: int):
    """Admin generates README.md on the verified branch, squashes & merges the PR, and closes its ticket."""
    task_key = ("merge_pr", pr_number)
    if not try_acquire_task(task_key):
        return
    try:
        with REPO_LOCK:
            repo = get_repo()
            pr = repo.get_pull(pr_number)

            if pr.state != "open":
                post_chat(ADMIN_BOT, channel_id, f"PR #{pr_number} is already `{pr.state}`—nothing to merge!")
                return

            project_rel_dir = infer_project_dir_from_pr(pr)
            project_slug = project_rel_dir.split("/")[-1]
            project_abs_dir = os.path.join(REPO_DIR, project_rel_dir)
            ticket_id = _extract_ticket_id(pr)

            # Generate/update README.md from the passing implementation before merging
            prepare_branch(pr.head.ref, from_main=False)
            code_snapshot = read_project_files(project_abs_dir)
            readme_prompt = (
                f"Write a concise, witty `README.md` (max 50 lines) for `{project_slug}` based on the verified implementation below.\n"
                f"Include sections: Overview, How It Works, and Usage Example.\n"
                f"Code in `{project_rel_dir}/`:\n{code_snapshot}\n\n"
                f'Return ONLY valid JSON: {{"README.md": "# ..."}}'
            )
            try:
                readme_files = extract_json(ask_bot(DEV_BOT, readme_prompt, use_coder=True))
                if isinstance(readme_files, dict) and "README.md" in readme_files:
                    apply_and_push_files(
                        project_rel_dir,
                        {"README.md": readme_files["README.md"]},
                        pr.head.ref,
                        f"docs({project_slug}): update README for PR #{pr_number}",
                    )
            except Exception as e:
                print(f"[docs] Skipping README generation on PR #{pr_number}: {e}")

            merge_pr_and_sync_main(pr)

            if ticket_id:
                close_ticket(ticket_id)

            remaining = len(get_tickets_by_stage(("to-do", "to do", "todo", "backlog")))
            next_note = f"{remaining} ticket(s) still queued in To-Do." if remaining else "The To-Do board is now completely clear!"
            announcement = ask_bot(
                ADMIN_BOT,
                f"Announce in 1-2 short sentences (NO code blocks, do NOT @mention anyone) that PR #{pr_number} for `{project_slug}` "
                f"is squashed & merged to `main` (with updated README.md), Ticket #{ticket_id or '?'} is closed, and {next_note}",
                use_coder=True,
                coder_plaintext=True,
            )
            announcement = re.sub(r"@(\w+)", r"\1", announcement)
            post_chat(ADMIN_BOT, channel_id, announcement)
    finally:
        release_task(task_key)


def start_ticket_work(channel_id: str, ticket_id: int):
    """Developer moves ticket to Doing, announces in #standup, codes PR, moves to Review, and pings Tester."""
    global CURRENT_DEV_TASK
    task_key = ("start_ticket", ticket_id)
    if not try_acquire_task(task_key):
        return
    try:
        with REPO_LOCK:
            DISPATCHED_TICKETS.discard(ticket_id)
            CURRENT_DEV_TASK = f"Actively writing code for Ticket #{ticket_id}"
            tasks = get_project_tasks()
            ticket = next((t for t in tasks if t["id"] == ticket_id), None)
            if not ticket:
                post_chat(DEV_BOT, channel_id, f"Could not find Ticket #{ticket_id} on Vikunja.")
                return

            title = ticket.get("title", "")
            desc = ticket.get("description", "")
            slug_match = re.search(r"\[([a-z0-9\-]+)\]", title.lower())
            project_slug = slug_match.group(1) if slug_match else "custom-app"
            project_rel_dir = f"projects/{project_slug}"
            project_abs_dir = os.path.join(REPO_DIR, project_rel_dir)
            branch_name = f"feat/{project_slug}-t{ticket_id}"

            # 1. @dave moves ticket to Doing and announces in #standup
            move_ticket_to_column(ticket_id, ("doing", "progress"))
            ack = ask_bot(
                DEV_BOT,
                f"Write 1 short sentence (NO code blocks, do NOT use @ or # symbols) announcing you moved "
                f"Ticket {ticket_id} ({title}) to Doing and are starting work on branch `{branch_name}`.",
                use_coder=True,
                coder_plaintext=True,
            )
            ack = re.sub(r"[@#]", "", ack).strip()
            post_chat(DEV_BOT, channel_id, ack)

            # 2. Branch, code, and open PR
            repo = get_repo()
            os.makedirs(project_abs_dir, exist_ok=True)
            prepare_branch(branch_name, from_main=True)

            existing_code = read_project_files(project_abs_dir)
            dev_prompt = (
                f"Implement Vikunja Ticket #{ticket_id}: {title}\n"
                f"Details:\n{desc}\n"
                f"Existing files in `{project_rel_dir}/`:\n{existing_code}\n\n"
                f"Rules:\n"
                f"- Put application code in `main.py` (or clean modules) and pytest unit tests in `test_main.py`.\n"
                f"- Keep all imports standard-library only so pytest runs cleanly.\n"
                f"- Make the content, messages, and logic genuinely witty, detailed, and rich (at least 5-8 varied items/cases, never a 4-item generic placeholder).\n"
                f"- Return ONLY a valid JSON object mapping filenames to full file contents."
            )
            pushed = devel_apply_code(
                project_rel_dir,
                branch_name,
                dev_prompt,
                retry_hint=f"You MUST implement Ticket #{ticket_id} ({title}) in `{project_rel_dir}/`.",
                commit_msg=f"feat({project_slug}): {title}",
            )

            if not pushed:
                move_ticket_to_column(ticket_id, ("blocking", "blocked"))
                post_chat(
                    ADMIN_BOT,
                    channel_id,
                    f"@founder Blocker alert: {DEV_BOT} failed to generate valid files for Ticket #{ticket_id}—moved to **Blocking**.",
                )
                return

            pr = create_pr(
                repo=repo,
                title=f"feat({project_slug}): {title}",
                body=f"Closes Vikunja Ticket #{ticket_id}.\n\n{desc}",
                head=branch_name,
                base="main",
            )

            # 3. @dave moves ticket to Review and pings @trus
            move_ticket_to_column(ticket_id, ("review", "qa", "testing"))
            handoff = ask_bot(
                DEV_BOT,
                f"Tell @{TESTER_BOT} in 1-2 short sentences (NO code blocks) that you moved Ticket #{ticket_id} to Review and opened PR #{pr.number}. Ask to run pytest.",
                use_coder=True,
                coder_plaintext=True,
            )
            if f"@{TESTER_BOT}" not in handoff.lower():
                handoff = f"@{TESTER_BOT} {handoff}"
            if f"#{pr.number}" not in handoff:
                handoff = f"{handoff} (PR #{pr.number})"
            post_chat(DEV_BOT, channel_id, handoff)
    finally:
        CURRENT_DEV_TASK = ""
        release_task(task_key)


def _extract_project_slug(title: str) -> str:
    m = re.search(r"\[([a-z0-9\-]+)\]", (title or "").lower())
    return m.group(1) if m else ""


def run_real_sprint(channel_id: str, project_slug: str, pitch: str):
    """Admin creates tickets in To-Do and orders @dave in #standup without moving cards himself."""
    with REPO_LOCK:
        ensure_repo_cloned()
        project_rel_dir = f"projects/{project_slug}"
        os.makedirs(os.path.join(REPO_DIR, project_rel_dir), exist_ok=True)

        plan_prompt = (
            f"The Founder pitched a new Python project '{project_slug}': \"{pitch}\"\n"
            f"Break this into 2 small, sequential engineering tickets (Ticket 1: core logic in main.py + pytest unit tests in test_main.py; "
            f"Ticket 2: CLI interface / edge cases in main.py + expanded pytest tests in test_main.py). "
            f"Do NOT include README or documentation tasks.\n\n"
            f"Reply in plain text using ONLY this exact format (no JSON, no code blocks, no sub-bullets):\n"
            f"TICKET 1: Short title\n"
            f"- 2-3 concrete sentences describing inputs, deterministic rules, and expected outputs.\n\n"
            f"TICKET 2: Short title\n"
            f"- 2-3 concrete sentences describing CLI flags/arguments, edge cases, and expected outputs."
        )
        raw_plan = ask_bot(ADMIN_BOT, plan_prompt, use_coder=True, coder_plaintext=True)

        tickets_plan = []
        for m in re.finditer(r"TICKET\s*\d+\s*:\s*(.+?)\n(.*?)(?=\nTICKET\s*\d+\s*:|\Z)", raw_plan, re.IGNORECASE | re.DOTALL):
            t_title = m.group(1).strip().strip("`*")
            t_spec = m.group(2).strip()
            if t_title and t_spec:
                tickets_plan.append({"title": t_title, "spec": t_spec})
            if len(tickets_plan) == 2:
                break

        if not tickets_plan:
            tickets_plan = [
                {
                    "title": f"Core implementation for {project_slug}",
                    "spec": f"- Implement {pitch} in main.py\n- Add pytest unit tests in test_main.py",
                }
            ]

        created_tickets = []
        for idx, item in enumerate(tickets_plan, start=1):
            t = create_ticket(
                f"[{project_slug}] #{idx}: {item['title']}",
                f"Project folder: `{project_rel_dir}/`\nSpec: {item['spec']}",
            )
            created_tickets.append((t, item))

        if len(created_tickets) >= 2:
            link_blocking_ticket(created_tickets[0][0]["id"], created_tickets[1][0]["id"])

        first_ticket, first_item = created_tickets[0]
        DISPATCHED_TICKETS.add(first_ticket["id"])

        ticket_list_str = ", ".join([f"#{t['id']} ({item['title']})" for t, item in created_tickets])
        announcement = ask_bot(
            ADMIN_BOT,
            f"Announce in 1-2 short sentences (NO code blocks, do NOT mention @{DEV_BOT} yet) that sprint `{project_slug}` started in `{project_rel_dir}/` "
            f"with Vikunja tickets: {ticket_list_str}.",
            use_coder=True,
            coder_plaintext=True,
        )
        announcement = re.sub(r"@(\w+)", r"\1", announcement).strip()
        post_chat(
            ADMIN_BOT,
            channel_id,
            f"{announcement}\n@{DEV_BOT}, please start working on Ticket #{first_ticket['id']} (`{first_item['title']}`).",
        )


def claim_next_card(room_id: str):
    """Admin checks To-Do and orders @dave in #standup without moving cards himself."""
    with BOARD_LOCK:
        if REPO_LOCK.locked():
            return
        with TASK_LOCK:
            if ACTIVE_TASKS:
                return
        if get_tickets_by_stage(("doing", "progress", "review")) or list(get_repo().get_pulls(state="open")):
            return

        blocked_slugs = {
            _extract_project_slug(t.get("title", ""))
            for t in get_tickets_by_stage(("blocking", "blocked"))
        } - {""}

        queued = sorted(
            [
                t for t in get_tickets_by_stage(("to-do", "to do", "todo", "backlog"))
                if t["id"] not in DISPATCHED_TICKETS
                and _extract_project_slug(t.get("title", "")) not in blocked_slugs
            ],
            key=lambda t: t["id"],
        )
        if not queued:
            return

        card = queued[0]
        DISPATCHED_TICKETS.add(card["id"])
        post_chat(ADMIN_BOT, room_id, f"@{DEV_BOT}, please start working on Ticket #{card['id']} ({card['title']}).")

