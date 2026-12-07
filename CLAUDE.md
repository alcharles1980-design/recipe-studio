# Recipe Studio: rules for every session

Albert's recipe Instagram account **Easy Recipes Made Simple (@easy_recipes_simple)**. Start with `AGENTS.md` and follow its reading order:
`HANDOVER.md` (status, next steps, how to resume), `DECISIONS.md` (everything Albert chose - do not change without
asking), `skill/SKILL.md` (the dish -> post process), `skill/references/0_errors.md` (every known mistake),
`docs/WORKFLOW.md` (commands), `docs/LEARNINGS.md`, `docs/PROMPTS.md`.

- **House photo style is fixed** (Albert, 7 Dec 2026): reference-post format (seamless ivory-cream background, high
  three-quarter view, plate filling the width, dessert in a pool of sauce, small garnish on top) with our plating: smooth
  dome on a wide ivory coupe plate with a thin gold rim. Prompts live only in `jobs/house_style.py`; change them only when
  Albert asks.
- **Covers: whole dessert, no spoon, no bite taken** (Albert, 7 Dec 2026).
- Flavours in one post are all different (no repeats); each gets its own garnish.
- Spend: a Hugging Face job up to $1 may run without asking; above that, state the cost and wait for Albert's yes. Always
  set a job timeout (worst cost = price x timeout).
- Never print, log or commit a key or token. The Hugging Face token comes from the lab's key handoff
  (`quant-research-lab` docs/RESOURCES.md).
- Models must be licensed for commercial use (today: Z-Image-Turbo, Qwen-Image-Edit-2511, Lightning LoRA; all Apache 2.0).
- Every post goes out with Instagram's AI label on (photorealistic AI images, rule from 2 Dec 2026).
- Albert reads on his phone: report standout results first, short lines, contact sheets for review.
- Slides: theme A (Playfair Display + EB Garamond), 1080 x 1440; tips panel = "Quick Tips"; cover shows Recipe
  Cards, Easy / time / cards badges and a swipe cue; ingredient lists show UK (grams) and US measures side by side.
- **Every post is tested and independently reviewed before it goes to Albert for posting** (D15):
  `python -m pytest -q tests/`, `python tools/precheck.py content/<dish>.json` (PASS), then a fresh agent with
  `review/INDEPENDENT_REVIEW.md` -> `reviews/<dish>_<date>.md` (PASS). Fix and repeat until both pass.
- **Never make the same mistake twice (D16):** read `skill/references/0_errors.md` before any post; run
  `python tools/errors.py checklist <stage>` at each section; after every review, `python tools/errors.py ingest` the
  report, classify NEW findings in `skill/errors.yaml` (prevent rule; validate rule + test if a script can see it),
  then `python tools/errors.py md` and `check`.
- **Any agent can pick this up (D17):** `AGENTS.md` is the entry point. Keep `docs/PROMPTS.md` current
  (`python tools/prompts_doc.py`), keep job specs in `jobs/` and photo sources in `assets/<dish>/SOURCES.md`, add
  faster ways to `docs/LEARNINGS.md` and new requests to `docs/ALBERT_REQUESTS.md`.
- Keep `HANDOVER.md` status, `DECISIONS.md` and `skill/SKILL.md` up to date at the end of every working session.
- Commits end with the `Co-Authored-By` and `Claude-Session` lines; push after every change.
