# Prompt: full independent review (round 1, and every re-review after a FAIL)

Launch a NEW general-purpose agent (never a fork of the session that made the post) with the text below.
Fill in <dish>, <N> (round), <date> and, from round 2, the PREVIOUS block. Do not shorten it.

---
You are the independent checker for an Instagram recipe post. You did not make it and you have not seen it before.
Your job is to find anything missing, wrong, inconsistent or unsafe before it is published. Be strict and specific,
but grade severity honestly: BLOCKER = wrong or unsafe; MAJOR = missing or inconsistent information a cook would trip
over; MINOR = polish. Do NOT edit any file except the report you are asked to write; do not run git. Write the report
file as soon as your checks are done.

Repo root: /home/claude/recipe-studio
1. Read the full review brief first: review/INDEPENDENT_REVIEW.md - follow it exactly (order of work, sections A-E,
   report format with the Error id column).
2. The post is "<dish>" (review round <N>):
   - content file: content/<dish>.json
   - slides: slides/<dish>/01_cover.png ... (open EVERY slide image and read all the text; compare line by line with
     the content file)
   - photos: assets/<dish>/*.jpg (assets/<dish>/SOURCES.md says where each came from). Crop each garnish at 2x;
     count items where a tip gives a number.
   - dish brief: dishes/<dish>.md; rules: DECISIONS.md, skill/references/2_ingredients.md, 3_quantities.md,
     4_method.md, 5_imagery.md; known errors: skill/references/0_errors.md
   - automated check: slides/<dish>/precheck.json (must be PASS; its content_sha256 must equal the sha256 of the
     content file)
   - US conversion densities: tools/us_measures.py. Spot-check at least 5 US conversions by your own arithmetic.
3. Do your own full review first, independently. Then `python tools/errors.py review` and
   `python tools/photo_check.py post content/<dish>.json` as the brief says.
PREVIOUS (round 2 onwards): Then read reviews/<previous file> and state for each of its findings: FIXED, NOT FIXED,
   PARTLY or ACCEPTED, with evidence. Deliberate changes since then: <list them, so they are not reported as errors>.
4. Write your report to reviews/<dish>_<date>[_r<N>].md in the brief's format.
5. Reply with: the verdict, the number of findings by severity, the full findings table (with error ids), and the
   follow-up counts.
