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
    PERSONAS,
    BOT_CONFIGS,
    shared_history,
    dm_histories,
    add_dm_history,
    get_bot_by_role,
)
from mm_tools import post_chat, open_bot_to_bot_dm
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
    apply_and_push_files,
    get_pr_feedback,
    get_git_summary,
    infer_project_dir_from_pr,
    write_project_files,
    read_project_files,
    checkout_branch,
    create_feature_branch,
    create_pr,
    comment_on_pr,
    run_git,
    run_pytest,
    get_repo,
    sync_monorepo,
    merge_pr_and_sync_main,
)

pr_attempts = {}  # Tracks QA retry count per PR number

REPO_LOCK = threading.Lock()
CURRENT_DEV_TASK = ""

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
]


def watercooler_banter(channel_id: str):
    """Triggers a safe 2-message office banter exchange when the studio is idle."""
    if REPO_LOCK.locked():
        return
    bots = list(BOT_CONFIGS.keys())
    if len(bots) < 2:
        return

    b1, b2 = random.sample(bots, 2)
    topic = random.choice(BANTER_TOPICS)

    msg1 = ask_bot(
        b1,
        f"You are {b1}. Say something brief to {b2} in #standup (do NOT address yourself). "
        f"Topic: {topic} (1 short and witty, sentence, NO code blocks, do NOT use @ or # symbols).",
        extra_context=get_live_studio_context(),
        include_history=False,
    )

    msg1 = re.sub(r"[@#]", "", msg1).strip()
    post_chat(b1, channel_id, msg1)

    msg2 = ask_bot(
        b2,
        f"{b1} just said in #standup: \"{msg1}\". Reply briefly in character "
        f"(1 short and witty sentence, NO code blocks, do NOT use @ or # symbols).",
        extra_context=get_live_studio_context(),
        include_history=False
    )
    msg2 = re.sub(r"[@#]", "", msg2).strip()
    post_chat(b2, channel_id, msg2)


def get_live_studio_context() -> str:
    parts = [get_board_summary(), get_git_summary()]
    if CURRENT_DEV_TASK:
        parts.append(f"Live Worker Status (@{DEV_BOT}): {CURRENT_DEV_TASK}")
    return "\n".join(p for p in parts if p)


def extract_json(raw_text: str) -> dict:
    """Safely extracts and merges one or more JSON objects from LLM output."""
    cleaned = re.sub(r"```(?:json)?", "", raw_text).replace("```", "").strip()
    decoder = json.JSONDecoder(strict=False)
    merged = {}
    idx = 0

    while idx < len(cleaned):
        start = cleaned.find("{", idx)
        if start == -1:
            break
        try:
            obj, end_idx = decoder.raw_decode(cleaned, start)
            if isinstance(obj, dict):
                merged.update(obj)
            idx = end_idx
        except json.JSONDecodeError:
            idx = start + 1

    if not merged:
        raise ValueError(f"Could not parse valid JSON from model output:\n{raw_text[:300]}")
    return merged


def ask_bot(
    bot_name: str,
    instruction: str,
    code_only: bool = False,
    extra_context: str = "",
    use_coder: bool = False,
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
    bot_cfg = BOT_CONFIGS.get(bot_name, {})
    temp = (
        bot_cfg.get("coder_temperature", 0.2)
        if use_coder
        else bot_cfg.get("temperature", 0.6)
    )

    payload = {
        "model": target_model,
        "system": PERSONAS[bot_name],
        "prompt": prompt,
        "stream": False,
        "think": False,
        "keep_alive": -1,
        "options": {
            "temperature": float(temp),
            "num_thread": 5,
        },
    }

    if use_coder:
        payload["format"] = "json"
        #payload["options"].update({
        #    "num_thread": 5,
        #})

    r = httpx.post(f"{target_url}/api/generate", json=payload, timeout=3600.0)
    r.raise_for_status()
    reply = r.json()["response"].strip()
    if code_only:
        reply = reply.replace("```python", "").replace("```", "").strip()
    elif not use_coder:
        reply = reply.strip('"').strip("'").strip()
    return reply


def brainstorm_sprint(channel_id: str):
    """Admin inspects existing projects, invents a fresh Python CLI app, and kicks off a sprint."""
    if REPO_LOCK.locked():
        post_chat(ADMIN_BOT, channel_id, "We already have a sprint in progress—will brainstorm once the board clears!")
        return

    projects_root = os.path.join(REPO_DIR, "projects")
    existing = sorted(os.listdir(projects_root)) if os.path.exists(projects_root) else []

    THEMES = [
        "passive-aggressive office politics",
        "over-engineered developer productivity metrics",
        "suspiciously strict breakroom appliance rules",
        "fake enterprise agile buzzword generators",
        "catastrophic Friday deployment risk calculators",
        "bureaucratic excuse & delay automation",
    ]
    seed_theme = random.choice(THEMES)
    idea_prompt = (
        f"Existing projects in `projects/`: {existing}\n"
        f"Invent ONE brand-new, small, self-contained Python CLI project (not in the existing list) "
        f"that fits a humorous corporate dev shop (e.g., excuse generator, meeting-time-waster calculator, "
        f"standup buzzword bingo, passive-aggressive email linter, or deploy-on-friday risk checker).\n"
        f"Theme inspiration: {seed_theme}\n"
        f"Return ONLY valid JSON in this exact format:\n"
        f'{{"slug": "kebab-case-name", "pitch": "A few clear sentences describing what main.py should do"}}'
    )
    raw = ask_bot(ADMIN_BOT, idea_prompt, use_coder=True, include_history=False)
    try:
        data = extract_json(raw)
        slug = re.sub(r"[^a-z0-9\-]", "", data.get("slug", "").lower().strip())
        pitch = data.get("pitch", "").strip()
        if not slug or not pitch or slug in existing:
            raise ValueError("Invalid or duplicate brainstorm idea")
    except Exception:
        slug = f"tool-{int(time.time()) % 10000}"
        pitch = "A Python CLI tool that calculates how many hours were wasted in status meetings and prints a sarcastic productivity score."

    idea_note = ask_bot(
        ADMIN_BOT,
        f"Announce in 1-2 short sentences (NO code blocks, do NOT use @ or # symbols) that you just brainstormed a new product `{slug}`: {pitch}, and you're spinning up the sprint tickets now!",
        include_history=False,
    )
    idea_note = re.sub(r"[@#]", "", idea_note).strip()
    post_chat(ADMIN_BOT, channel_id, idea_note)

    run_real_sprint(channel_id, slug, pitch)


def devel_apply_code(project_rel_dir: str, branch_name: str, prompt: str, retry_hint: str, commit_msg: str) -> bool:
    """Helper for Developer bot to generate code JSON, write files, nudge once if unchanged, and push."""
    project_abs_dir = os.path.join(REPO_DIR, project_rel_dir)
    fixed_files = extract_json(ask_bot(DEV_BOT, prompt, use_coder=True))
    if apply_and_push_files(project_rel_dir, fixed_files, branch_name, commit_msg):
        return True

    retry_prompt = (
        f"You returned identical files with zero changes. {retry_hint}\n"
        f"Current files:\n{read_project_files(project_abs_dir)}\n\n"
        f"Return ONLY the updated JSON object mapping filenames to file contents."
    )
    fixed_files = extract_json(ask_bot(DEV_BOT, retry_prompt, use_coder=True))
    return apply_and_push_files(project_rel_dir, fixed_files, branch_name, commit_msg)


def handle_dm_message(bot_name: str, dm_channel_id: str, user_text: str, bot_map: dict):
    add_dm_history(bot_name, "Founder", user_text)
    live_state = get_live_studio_context()
    dm_transcript = "\n".join(dm_histories[bot_name][-20:])

    teammates = [f"@{name}" for name in BOT_CONFIGS if name != bot_name]
    names_pattern = "|".join(re.escape(name) for name in BOT_CONFIGS)
    dm_regex = rf"\[DM\s+@?({names_pattern}):\s*(.+?)\]"

    instruction = (
        f"You are in a Direct Message with the Founder. Have a natural, helpful conversation in character.\n"
        f"Only reference the 'Live studio state' below if the Founder asks about tickets, PRs, or repo status.\n"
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


def resolve_pr_from_review(channel_id: str, pr_number: int):
    """Reads Founder's GitHub PR review, directs developer to fix, and pings tester."""
    global CURRENT_DEV_TASK
    with REPO_LOCK:
        CURRENT_DEV_TASK = f"Applying Founder review feedback on PR #{pr_number}"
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

            # 1. Admin reads the Founder's review and briefs Developer (without @mentioning DEV_BOT so it doesn't double-trigger)
            summary = ask_bot(
                ADMIN_BOT,
                f"You read the Founder's review on PR #{pr_number}:\n{feedback}\n\n"
                f"Summarize in 1-2 short sentences (NO code blocks, do NOT @mention anyone) that {DEV_BOT} is pushing the fix now.",
                include_history=False,
            )
            summary = re.sub(r"@(\w+)", r"\1", summary)
            post_chat(ADMIN_BOT, channel_id, summary)

            # 2. Check out PR branch and have Developer push the review fix
            checkout_branch(branch_name)
            fix_prompt = (
                f"Founder review on GitHub PR #{pr_number}:\n{feedback}\n\n"
                f"Current files in `{project_rel_dir}/`:\n{read_project_files(project_abs_dir)}\n\n"
                f"Apply all requested changes and return ONLY a valid JSON object mapping filenames to file contents."
            )
            devel_apply_code(
                project_rel_dir,
                branch_name,
                fix_prompt,
                retry_hint=f"You MUST modify files in `{project_rel_dir}/` to address: {feedback}",
                commit_msg=f"fix: address founder review on PR #{pr_number}",
            )

            # 3. Hand off to Tester in #standup so handle_tester_mention() triggers on next poll
            pr_attempts.pop(pr_number, None)
            handoff = ask_bot(
                DEV_BOT,
                f"Tell @{TESTER_BOT} you pushed the review fix on PR #{pr_number}. "
                f"Reply in 1-2 short sentences (NO code blocks) asking to run pytest.",
                include_history=False,
            )
            if f"@{TESTER_BOT}" not in handoff.lower():
                handoff = f"@{TESTER_BOT} {handoff}"
            if f"#{pr_number}" not in handoff:
                handoff = f"{handoff} (PR #{pr_number})"
            post_chat(DEV_BOT, channel_id, handoff)
        finally:
            CURRENT_DEV_TASK = ""


def _extract_ticket_id(pr) -> int | None:
    """Extracts Vikunja Ticket #ID from PR body ('Closes Vikunja Ticket #12') or branch name."""
    match = re.search(r"Ticket\s*#(\d+)", pr.body or "", re.IGNORECASE)
    if match:
        return int(match.group(1))
    branch_match = re.search(r"-t(\d+)$", pr.head.ref)
    return int(branch_match.group(1)) if branch_match else None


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
    """Tester checks out PR branch, runs pytest, and tags Admin, Developer, or Founder."""
    with REPO_LOCK:
        repo = get_repo()
        pr = repo.get_pull(pr_number)

        if pr.state != "open":
            post_chat(TESTER_BOT, channel_id, f"PR #{pr_number} is already `{pr.state}`—skipping test run.")
            return

        project_rel_dir = infer_project_dir_from_pr(pr)
        ticket_id = _extract_ticket_id(pr)
        checkout_branch(pr.head.ref)

        attempt = pr_attempts.get(pr_number, 0) + 1
        pr_attempts[pr_number] = attempt

        passed, test_output = run_pytest(project_rel_dir)

        if passed:
            pr_attempts.pop(pr_number, None)
            signoff = ask_bot(
                TESTER_BOT,
                f"All pytest tests PASSED on attempt {attempt}/3 for PR #{pr_number}! "
                f"Write 1 short sentence addressed directly to @{ADMIN_BOT} (do NOT mention @{DEV_BOT} or @{TESTER_BOT}) to merge PR #{pr_number}.",
                include_history=False,
            )
            signoff = re.sub(rf"@({re.escape(DEV_BOT)}|{re.escape(TESTER_BOT)})\b", r"\1", signoff, flags=re.IGNORECASE)
            if f"@{ADMIN_BOT}" not in signoff.lower():
                signoff = f"@{ADMIN_BOT} {signoff}"
            if f"#{pr_number}" not in signoff:
                signoff = f"{signoff} (PR #{pr_number})"
            post_chat(TESTER_BOT, channel_id, signoff)
            return

        if ticket_id:
            move_ticket_to_column(ticket_id, ("doing", "progress"))

        if attempt < 3:
            summary = ask_bot(
                TESTER_BOT,
                f"Pytest FAILED (attempt {attempt}/3) on PR #{pr_number}:\n{test_output}\n"
                f"Summarize the exact failure in 1-2 sentences (NO code blocks) and tag @{DEV_BOT} to fix PR #{pr_number}.",
                include_history=False,
            )
            if f"@{DEV_BOT}" not in summary.lower():
                summary = f"@{DEV_BOT} {summary}"
            if f"#{pr_number}" not in summary:
                summary = f"{summary} (PR #{pr_number})"
            post_pr_and_ticket_note(
                pr,
                ticket_id,
                f"### QA Failure (Attempt {attempt}/3 by @{TESTER_BOT})\n{summary}\n\n```text\n{test_output}\n```",
            )
            post_chat(TESTER_BOT, channel_id, f"{summary}\n```text\n{test_output}\n```")
        else:
            pr_attempts.pop(pr_number, None)
            diag = (
                f"### QA / Dev Blocker Report (PR #{pr_number} on `{pr.head.ref}`)\n"
                f"**Status:** Auto-closed PR #{pr_number} after 3 failed attempts.\n"
                f"**Instructions for Debugger (`@chan`):** Inspect the failing assertion or syntax error below, "
                f"review `projects/{project_rel_dir.split('/')[-1]}/` on `main` (or branch `{pr.head.ref}`), "
                f"and propose a root-cause fix before moving back to `To-Do`.\n\n"
                f"```text\n{test_output[-1500:]}\n```"
            )
            post_pr_and_ticket_note(pr, ticket_id, diag)
            pr.edit(state="closed")
            if ticket_id:
                move_ticket_to_column(ticket_id, ("blocking", "blocked"))
                ticket = next((t for t in get_project_tasks() if t["id"] == ticket_id), None)
                if ticket and "Debugger Fix Instructions" not in ticket.get("description", ""):
                    run_in_bg(debug_blocking_ticket, channel_id, ticket_id)
            post_chat(
                TESTER_BOT,
                channel_id,
                f"@founder Blocker alert: PR #{pr_number} failed QA 3 times—closed PR and moved Ticket #{ticket_id or '?'} to **Blocking** so the queue keeps moving!\n"
                f"```text\n{test_output[-500:]}\n```",
            )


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
            checkout_branch(pr.head.ref)
            prompt = f"Report on PR #{pr_number}:\n{trigger_text}\n{get_pr_feedback(repo, pr_number)}\n\nFiles in `{rel_dir}/`:\n{read_project_files(abs_dir)}\n\nFix all issues and return ONLY a valid JSON object mapping filenames to complete updated file contents."
            pushed = devel_apply_code(rel_dir, pr.head.ref, prompt, f"Fix PR #{pr_number}: {trigger_text}", f"fix: resolve issues on PR #{pr_number}")

            if pushed:
                tid = _extract_ticket_id(pr)
                if tid:
                    move_ticket_to_column(tid, ("review", "qa", "testing"))
                reply = ask_bot(DEV_BOT, f"Tell @{TESTER_BOT} you pushed fixes to PR #{pr_number}. Reply in 1-2 short sentences (NO code blocks).", include_history=False)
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

        comments = get_ticket_comments(ticket_id)
        slug_match = re.search(r"\[([a-z0-9\-]+)\]", title.lower())
        project_slug = slug_match.group(1) if slug_match else "custom-app"
        project_abs_dir = os.path.join(REPO_DIR, "projects", project_slug)

        sync_monorepo()
        code_snapshot = read_project_files(project_abs_dir)

        diag_prompt = (
            f"Analyze blocked Vikunja Ticket #{ticket_id}: {title}\n"
            f"Original Spec:\n{desc}\n\n"
            f"Blocker & Test Comments:\n{comments or '(No comments yet)'}\n\n"
            f"Current files on `main` in `projects/{project_slug}/`:\n{code_snapshot}\n\n"
            f"Identify the exact root cause of why the previous PR failed `pylint -E` / `pytest` or failed to produce changes, "
            f"and provide concrete, step-by-step fix instructions for {DEV_BOT}.\n"
            f"Return ONLY valid JSON in this exact format:\n"
            f'{{"root_cause": "Clear explanation of the bug", "fix_instructions": ["Step 1...", "Step 2..."]}}'
        )
        raw_diag = ask_bot(DEBUGGER_BOT, diag_prompt, use_coder=True, include_history=False)
        try:
            parsed = extract_json(raw_diag)
            rc = parsed.get("root_cause", raw_diag)
            steps = "\n".join(f"- {s}" for s in parsed.get("fix_instructions", []))
            root_cause = f"**Root Cause:** {rc}\n\n**Fix Instructions:**\n{steps}" if steps else rc
        except Exception:
            root_cause = raw_diag

        # Mirror @chan's root-cause comment onto both the Vikunja ticket and the closed PR (if referenced in comments)
        pr_ref = re.search(r"PR\s*#(\d+)", comments or "")
        pr_obj = get_repo().get_pull(int(pr_ref.group(1))) if pr_ref else None
        post_pr_and_ticket_note(pr_obj, ticket_id, f"### Root-Cause Analysis by @{DEBUGGER_BOT}\n{root_cause}")

        updated_desc = f"{desc}\n\n---\n### Debugger Fix Instructions (@{DEBUGGER_BOT})\n{root_cause}"
        update_ticket(ticket_id, title, updated_desc, done=False)
        move_ticket_to_column(ticket_id, ("to-do", "to do", "todo", "backlog"))

        summary = ask_bot(
            DEBUGGER_BOT,
            f"Summarize your root-cause diagnosis for Ticket #{ticket_id} in 1-2 short sentences (NO code blocks, do NOT use @ or # symbols) "
            f"and note that you left fix instructions on the ticket and moved it back to To-Do.",
            include_history=False,
        )
        summary = re.sub(r"[@#]", "", summary).strip()
        post_chat(DEBUGGER_BOT, channel_id, summary)


def handle_admin_mention(channel_id: str, pr_number: int):
    """Admin squashes & merges an approved PR, closes its specific Vikunja ticket, and announces it."""
    with REPO_LOCK:
        repo = get_repo()
        pr = repo.get_pull(pr_number)

        if pr.state != "open":
            post_chat(ADMIN_BOT, channel_id, f"PR #{pr_number} is already `{pr.state}`—nothing to merge!")
            return

        project_slug = infer_project_dir_from_pr(pr).split("/")[-1]
        ticket_id = _extract_ticket_id(pr)
        merge_pr_and_sync_main(pr)

        if ticket_id:
            move_ticket_to_column(ticket_id, ("done", "complete"))
            close_ticket(ticket_id)

        remaining = len(get_tickets_by_stage(("to-do", "to do", "todo", "backlog")))
        next_note = f"{remaining} ticket(s) still queued in To-Do." if remaining else "The To-Do board is now completely clear!"
        announcement = ask_bot(
            ADMIN_BOT,
            f"Announce in 1-2 short sentences (NO code blocks, do NOT @mention anyone) that PR #{pr_number} for `{project_slug}` "
            f"is squashed & merged to `main`, Ticket #{ticket_id or '?'} is Done, and {next_note}",
            include_history=False,
        )
        announcement = re.sub(r"@(\w+)", r"\1", announcement)
        post_chat(ADMIN_BOT, channel_id, announcement)


def start_ticket_work(channel_id: str, ticket_id: int):
    """Developer claims a Vikunja ticket, codes it on a feature branch, opens a PR, and pings Tester."""
    global CURRENT_DEV_TASK
    with REPO_LOCK:
        CURRENT_DEV_TASK = f"Actively writing/fixing code for Ticket #{ticket_id}"
        try:
            tasks = get_project_tasks()
            ticket = next((t for t in tasks if t["id"] == ticket_id), None)
            if not ticket:
                post_chat(DEV_BOT, channel_id, f"Could not find Ticket #{ticket_id} on Vikunja.")
                return

            move_ticket_to_column(ticket_id, ("doing", "progress"))

            title = ticket.get("title", "")
            desc = ticket.get("description", "")
            slug_match = re.search(r"\[([a-z0-9\-]+)\]", title.lower())
            project_slug = slug_match.group(1) if slug_match else "custom-app"
            project_rel_dir = f"projects/{project_slug}"
            project_abs_dir = os.path.join(REPO_DIR, project_rel_dir)

            repo = get_repo()
            sync_monorepo()
            branch_name = f"feat/{project_slug}-t{ticket_id}"
            create_feature_branch(project_rel_dir, branch_name)

            existing_code = read_project_files(project_abs_dir)
            dev_prompt = (
                f"Implement Vikunja Ticket #{ticket_id}: {title}\n"
                f"Details:\n{desc}\n"
                f"Existing files in `{project_rel_dir}/`:\n{existing_code}\n\n"
                f"Rules:\n"
                f"- Put application code in `main.py` (or clean modules) and pytest unit tests in `test_main.py`.\n"
                f"- Keep all imports standard-library only so pytest runs cleanly.\n"
                f"- Make the content, messages, and logic genuinely witty, detailed, and rich (at least 10-15 varied items/cases, never a 4-item generic placeholder).\n"
                f"- Return ONLY a valid JSON object mapping filenames to full file contents."
            )
            devel_apply_code(
                project_rel_dir,
                branch_name,
                dev_prompt,
                retry_hint=f"You MUST implement Ticket #{ticket_id} ({title}) in `{project_rel_dir}/`.",
                commit_msg=f"feat({project_slug}): {title}",
            )

            pr = create_pr(
                repo=repo,
                title=f"feat({project_slug}): {title}",
                body=f"Closes Vikunja Ticket #{ticket_id}.\n\n{desc}",
                head=branch_name,
                base="main",
            )
            move_ticket_to_column(ticket_id, ("review", "qa", "testing"))

            handoff = ask_bot(
                DEV_BOT,
                f"Tell @{TESTER_BOT} in 1-2 short sentences (NO code blocks) that Ticket #{ticket_id} is in Review and PR #{pr.number} is open. Ask to run pytest.",
                include_history=False,
            )
            if f"@{TESTER_BOT}" not in handoff.lower():
                handoff = f"@{TESTER_BOT} {handoff}"
            if f"#{pr.number}" not in handoff:
                handoff = f"{handoff} (PR #{pr.number})"
            post_chat(DEV_BOT, channel_id, handoff)
        finally:
            CURRENT_DEV_TASK = ""


def dispatch_mention(room_id: str, sender: str, msg: str):
    low = msg.lower()
    if "blocker alert" in low:
        return
    ticket_hit = re.search(r"ticket\s*#(\d+)", low)
    pr_hit = re.search(r"pr\s*#(\d+)", low)

    if f"@{DEV_BOT}" in low and ticket_hit and sender != f"@{DEV_BOT}":
        run_in_bg(start_ticket_work, room_id, int(ticket_hit.group(1)))
    elif f"@{TESTER_BOT}" in low and pr_hit and sender != f"@{TESTER_BOT}":
        run_in_bg(handle_tester_mention, room_id, int(pr_hit.group(1)))
    elif f"@{ADMIN_BOT}" in low and pr_hit and sender != f"@{ADMIN_BOT}":
        run_in_bg(handle_admin_mention, room_id, int(pr_hit.group(1)))
    elif f"@{DEV_BOT}" in low and pr_hit and sender != f"@{DEV_BOT}":
        run_in_bg(handle_developer_mention, room_id, int(pr_hit.group(1)), msg)
    elif f"@{DEBUGGER_BOT}" in low and ticket_hit and sender != f"@{DEBUGGER_BOT}":
        run_in_bg(debug_blocking_ticket, room_id, int(ticket_hit.group(1)))
    elif sender == "@founder" and ("brainstorm" in low):
        run_in_bg(brainstorm_sprint, room_id)
    elif sender == "@founder":
        if any(tag in low for tag in ("@all", "@channel", "@here")):
            post_chat(ADMIN_BOT, room_id, ask_bot(ADMIN_BOT, f"Founder addressed the whole team (@all): \"{msg}\". Reply on behalf of the team in character.", extra_context=get_live_studio_context()))
            return
        for bot in BOT_CONFIGS:
            if f"@{bot}" in low:
                post_chat(bot, room_id, ask_bot(bot, f"Founder said: \"{msg}\". Reply in character.", extra_context=get_live_studio_context()))
                break


def _extract_project_slug(title: str) -> str:
    m = re.search(r"\[([a-z0-9\-]+)\]", (title or "").lower())
    return m.group(1) if m else ""


def claim_next_card(room_id: str):
    if REPO_LOCK.locked():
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
            if _extract_project_slug(t.get("title", "")) not in blocked_slugs
        ],
        key=lambda t: t["id"],
    )
    if not queued:
        return

    card = queued[0]
    move_ticket_to_column(card["id"], ("doing", "progress"))
    post_chat(ADMIN_BOT, room_id, f"@{DEV_BOT} Ticket #{card['id']} ({card['title']}) is up next!")


def run_real_sprint(channel_id: str, project_slug: str, pitch: str):
    global CURRENT_DEV_TASK
    with REPO_LOCK:
        CURRENT_DEV_TASK = f"Planning sprint `{project_slug}`"
        try:
            repo = get_repo()
            sync_monorepo()
            project_rel_dir = f"projects/{project_slug}"
            project_abs_dir = os.path.join(REPO_DIR, project_rel_dir)
            os.makedirs(project_abs_dir, exist_ok=True)

            # 1. Admin plans 2 concrete tickets from the Founder's pitch
            plan_prompt = (
                f"The Founder pitched a new Python project '{project_slug}': \"{pitch}\"\n"
                f"Break this into 2 small, sequential engineering tickets (Ticket 1: core logic + pytest unit tests; "
                f"Ticket 2: CLI interface / edge cases + expanded pytest tests).\n"
                f"Return ONLY valid JSON in this exact format:\n"
                f'{{"tickets": [{{"title": "Short title", "spec": "Clear acceptance criteria"}}]}}'
            )
            raw_plan = ask_bot(ADMIN_BOT, plan_prompt, use_coder=True)
            try:
                tickets_plan = extract_json(raw_plan).get("tickets", [])[:2]
                if not tickets_plan:
                    raise ValueError("Empty tickets list")
            except Exception:
                tickets_plan = [
                    {"title": f"Core implementation for {project_slug}", "spec": f"Implement {pitch} in main.py with pytest tests in test_main.py."},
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

            ticket_list_str = ", ".join([f"#{t['id']} ({item['title']})" for t, item in created_tickets])
            announcement = ask_bot(
                ADMIN_BOT,
                f"Announce in 1-2 short sentences (NO code blocks, do NOT @mention anyone) that sprint `{project_slug}` started in `{project_rel_dir}/`! "
                f"You created Vikunja tickets: {ticket_list_str}, and {DEV_BOT} is starting the first ticket now.",
                include_history=False,
            )
            announcement = re.sub(r"@(\w+)", r"\1", announcement)
            post_chat(ADMIN_BOT, channel_id, announcement)

            # 2. Kick off the first ticket -> Branch -> Code+Tests -> PR -> Ping Tester
            ticket, item = created_tickets[0]
            CURRENT_DEV_TASK = f"Actively writing code on CPU for Ticket #{ticket['id']} ({item['title']})"
            move_ticket_to_column(ticket["id"], ("progress", "doing"))

            branch_name = f"feat/{project_slug}-t{ticket['id']}"
            create_feature_branch(project_rel_dir, branch_name)

            existing_code = read_project_files(project_abs_dir)
            dev_prompt = (
                f"Implement Vikunja Ticket #{ticket['id']}: {item['title']}\n"
                f"Spec: {item['spec']}\n"
                f"Overall project pitch: {pitch}\n"
                f"Existing files in `{project_rel_dir}/`:\n{existing_code}\n\n"
                f"Rules:\n"
                f"- Put application code in `main.py` (or clean modules) and pytest unit tests in `test_main.py`.\n"
                f"- Keep all imports standard-library only so pytest runs cleanly.\n"
                f"- For randomized or time-dependent functions, test properties — NEVER assert exact hardcoded random strings.\n"
                f"- Make the content, messages, and logic genuinely witty, detailed, and rich (at least 10-15 varied items/cases, never a 4-item generic placeholder)."
                f"- Return ONLY a valid JSON object mapping filenames to full file contents."
            )
            devel_apply_code(
                project_rel_dir,
                branch_name,
                dev_prompt,
                retry_hint=f"You MUST implement Ticket #{ticket['id']} ({item['title']}: {item['spec']}) in `{project_rel_dir}/`.",
                commit_msg=f"feat({project_slug}): {item['title']}",
            )
            pr = create_pr(
                repo=repo,
                title=f"feat({project_slug}): {item['title']}",
                body=f"Closes Vikunja Ticket #{ticket['id']}.\n\nSpec: {item['spec']}",
                head=branch_name,
                base="main",
            )
            move_ticket_to_column(ticket["id"], ("review", "qa", "testing"))

            handoff = ask_bot(
                DEV_BOT,
                f"Tell @{TESTER_BOT} in 1-2 short sentences (NO code blocks) that you moved Ticket #{ticket['id']} to In Review and opened PR #{pr.number} ({pr.html_url}). Ask to run pytest.",
            )
            if f"@{TESTER_BOT}" not in handoff.lower():
                handoff = f"@{TESTER_BOT} {handoff}"
            if f"#{pr.number}" not in handoff:
                handoff = f"{handoff} (PR #{pr.number})"
            post_chat(DEV_BOT, channel_id, handoff)
        finally:
            CURRENT_DEV_TASK = ""

