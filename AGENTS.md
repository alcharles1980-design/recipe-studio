# AGENTS.md - start here (any AI agent, tool or person)

This repo holds everything needed to carry on Albert's recipe Instagram account **Easy Recipes Made Simple
(@easy_recipes_simple)**: the process, every prompt, every decision, every mistake made so far and how to avoid it, and
the code that makes the photos and slides. It is written so that any agent (Claude, another model, a script, a person)
can pick the work up at its current stage without asking Albert to repeat anything.

## 1. Read in this order (about 20 minutes)
1. `HANDOVER.md` - status, next steps, how to resume in a fresh workspace (keys, GPU, storage).
2. `DECISIONS.md` - everything Albert chose. **Never change a decided thing without asking him.**
3. `skill/SKILL.md` - how to make a post, section by section (the skill), with `skill/references/`.
4. `skill/references/0_errors.md` - **every mistake found so far and the rule that prevents it** (read before any work).
5. `docs/WORKFLOW.md` - the runbook: exact commands in order, with time and cost per step.
6. `docs/LEARNINGS.md` - the fastest known way to do each step, and what to try next.
7. `docs/PROMPTS.md` - every prompt in use (house photo style, each published photo, reviewer launch prompts).
8. `docs/ALBERT_REQUESTS.md` - what Albert asked for, in order, in his words.
`CLAUDE.md` holds the same standing rules for Claude sessions; they apply to any agent.

## 2. Hard rules (no exceptions)
- **Never print, log or commit a key or token.** Keys come from the lab's key handoff into files (HANDOVER section 4).
  Never ask Albert to paste one.
- **Spend:** a paid run up to $1 may go ahead; above that, state the cost and wait for Albert's yes. Every GPU job has a
  timeout (worst cost = price x timeout).
- **Models must be licensed for commercial use** (today: Z-Image-Turbo, Qwen-Image-Edit-2511, Lightning LoRA; Apache 2.0).
- **Every post goes out with Instagram's AI label on.**
- **Nothing reaches Albert unchecked:** automated tests + precheck PASS, then an independent review by a fresh agent
  with no shared context, PASS (D15). After any later change, a confirmation review (catalogue E110).
- **Learn from every review:** every finding is filed in `skill/errors.yaml` with a prevention rule, and where a script
  can catch it, an automatic check and a test (the update protocol in `skill/references/0_errors.md`).
- Commits end with the `Co-Authored-By` and session lines (CLAUDE.md); push after every change.

## 3. Where things stand
Never from memory: run `python tools/session.py start` (read-only), then read `HANDOVER.md` section 0 "Now". For one
post: `python tools/session.py status <dish>` gives each stage and the next action, read from the files on disk.

## 4. The loop for every post (short form; full form in docs/WORKFLOW.md)
1. Pre-flight: read `skill/references/0_errors.md`; `python tools/errors.py checklist <stage>` at each section.
2. Plan the dish (`dishes/<dish>.md`, ratio RULES in `tools/validate.py`), garnishes from the render list (5_imagery 5.5a).
3. Photos: master + clean base on Hugging Face GPU (`jobs/`), `tools/photo_check.py base` must PASS, then one batched
   edit job for all flavours (2-3 seeds each); pick at 2x; record in `assets/<dish>/SOURCES.md`.
4. Content: `content/<dish>.json`; `tools/us_measures.py fill`; `tools/validate.py` 0 FAIL.
5. `python -m pytest -q tests/` and `python tools/precheck.py content/<dish>.json` -> PASS.
6. Independent review with `review/prompts/full_review.md`; `tools/errors.py ingest` the report; fix; repeat to PASS.
7. Keep the docs current: `tools/errors.py md`, `tools/prompts_doc.py`, HANDOVER status, LEARNINGS; commit, push;
   upload slides to Hugging Face; deliver to Albert (contact sheet, cover, one card, verdict, AI-label reminder).

## 5. Tool-neutral notes
- "Independent review" means any fresh model session or person that did not make the post and gets only the files and
  `review/prompts/*.md` - never a continuation or fork of the making session.
- GPU jobs run on Hugging Face Jobs from any shell with the token (`jobs/launch.py`); nothing depends on a particular
  agent product.
- Slides render with Playwright + Chrome (`render.py`); fonts are in `fonts/` (OFL).
- Everything checkable is a script with an exit code: `pytest`, `tools/precheck.py`, `tools/errors.py check`,
  `tools/prompts_doc.py --check`, `tools/photo_check.py base`.

## 6. Before you stop (handing over to the next agent)
- Rewrite `HANDOVER.md` section 0 "Now" (current post, stage, next action, waiting on Albert, jobs in flight, last
  message sent).
- `python tools/session.py end` must say HAND-OFF READY: tests, error catalogue, PROMPTS.md, fresh precheck, no
  unfetched GPU job, committed and pushed, skill package rebuilt after a skill change.
- New learnings in `docs/LEARNINGS.md`, new mistakes in `skill/errors.yaml`, new prompts or job specs in `jobs/`, new
  photos in `assets/<dish>/SOURCES.md`, large outputs on Hugging Face (`recipe/`).

<!-- agent-team:begin (managed by agent-team-template; `install.sh --update` refreshes this block; edit above or below it) -->
## Agent-team layer (shared across Albert's repos)
This repo's own rules above come first. The agent-team layer adds:
- **Where this repo keeps things:** `.agent-team.yaml` maps the continuity layers to this repo's own files (handover, decisions, session commands, tests). `python scripts/adapter.py show` prints the mapping.
- **Per-chat state:** `sessions/active/<branch>.md` holds the objective, current task and exact next step for each chat or branch. One chat = one branch = one worktree (`scripts/worktree.sh`).
- **After every task, a retro:** `python scripts/retro.py …` then `python scripts/learn.py` (see `learning/LOOP.md`). Workflow and agent lessons go there; this repo's own catalogue (see `native_learning` in `.agent-team.yaml`) still takes the findings it is built for.
- **Guardrails for every tool:** git hooks in `.githooks/` (secrets, big files, main-branch pushes, syntax) and `.claude/` hooks for Claude Code. No hooks running? Use `bash scripts/session.sh start|end`.
- **Open every reply with** `Objective: … | Task: …`. Universal rules: `.claude/CLAUDE.md` (and `continuity/PROTOCOL.md` for hand-offs to any LLM).
<!-- agent-team:end -->
