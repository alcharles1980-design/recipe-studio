# 7. Test and independent review: the gate before every post (DECISIONS D15)

No post goes to Albert for publishing until **both** checks pass and the results are saved in the repo.

## 7.1 Automated tests (every time the code or a post changes)
```bash
python -m pytest -q tests/                        # the checks themselves still work (good post passes, known faults caught)
python tools/precheck.py content/<dish>.json      # this post: content rules + assets + render -> slides/<dish>/precheck.json
```
- `precheck.py` runs `tools/validate.py` (ratios, formats, °C/°F, UK + US measures, lists vs method, enzyme fruits,
  repeats), checks every photo exists, re-renders every slide, fails on any text that still overflows, checks the
  slide count and size, and writes `slides/<dish>/precheck.json` with the content hash.
- Must end `PRECHECK PASS`. Warnings are read and either fixed or accepted (say which in the report to Albert).
- When a new fault type is found in review, add a test for it in `tests/test_checks.py` and a rule in validate.py,
  so it is caught automatically next time.

## 7.2 Independent review (a fresh agent, every post)
- Start a **new agent with no shared context** (Agent tool, general-purpose - never a fork of the session that made
  the post). Give it `review/INDEPENDENT_REVIEW.md` and the dish name; it must open every slide image and read every
  line against the content file, the photos, the dish brief and the rules.
- It writes `reviews/<dish>_<YYYY-MM-DD>.md` (round 1) or `reviews/<dish>_<YYYY-MM-DD>_r<N>.md` (round N): verdict, counts, a findings table (BLOCKER / MAJOR / MINOR) and what it
  found correct for each section A-E.
- Fix every BLOCKER and MAJOR (content file, photos or render), re-run 7.1, and run a fresh review again until the
  verdict is PASS. MINOR items: fix or list them for Albert.
- Keep every review file (they are the audit trail). Record the final verdict in HANDOVER.md status.
- Launch the reviewer with the saved prompts: `review/prompts/full_review.md` (round 1 and every FAIL re-review) and
  `review/prompts/confirmation_review.md` (after changes to a passed post). Fill in the placeholders; do not shorten.

## 7.2a Learning from the review (the error catalogue)
- Each finding carries an error id (E-number from `skill/errors.yaml`) or NEW.
- `python tools/errors.py ingest reviews/<file>.md` records the tagged findings; NEW ones get an entry by hand with the
  rule that would have prevented them (`prevent`), and an automatic check + test whenever a script can see it.
- `python tools/errors.py md && python tools/errors.py check && python -m pytest -q tests/` must pass before commit.
- `tests/test_errors_catalogue.py` fails if any finding in `reviews/` is unclassified, so nothing is lost.
- A confirmation round is needed after any change to a passed post (E110).

## 7.3 What the reviewer cross-checks (summary of the brief)
A. Slide text equals the content file: nothing cut off, missing or changed; cover and closing correct.
B. Recipe completeness: ingredients <-> method <-> photo garnish and sauce; servings = moulds; 5 steps; 3 tips.
C. Quantities and conversions: ratios in range; at least 5 US conversions recomputed; grams in text have US.
D. Food safety: enzyme fruits, gelatin never boiled, acidic purées, anything unsafe or misleading.
E. Consistency and house rules: names, spelling, no repeats, photo style, cover rules, no stray objects.
