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

## 3. Where things stand (7 Dec 2026)
- First post, **10 Panna Cotta Variations**: done and independently reviewed (5 rounds, final PASS). Slides in
  `slides/pannacotta/`, photos in `assets/pannacotta/`, recipes in `content/pannacotta.json`.
- Caption pack (Section 8) built 7 Dec: `content/pannacotta_caption.json` -> `slides/pannacotta/caption.txt`,
  `alt_text.txt`, `POSTING.md`. Albert posts by hand in the app (AI label on).
- Next: open questions for Albert (HANDOVER 2a), then a generic dish pipeline and the next dish.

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
- `python -m pytest -q tests/` passes (it also checks that `0_errors.md` and `docs/PROMPTS.md` are current).
- HANDOVER.md status and next steps are true; new learnings are in `docs/LEARNINGS.md`; new mistakes in `skill/errors.yaml`.
- New prompts or job specs are in `jobs/`; new photos are in `assets/<dish>/SOURCES.md`.
- Everything is committed and pushed; large outputs are on Hugging Face (`recipe/`).
