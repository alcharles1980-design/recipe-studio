# Prompt: confirmation review (after any change to a post that already passed)

Rule E110: nothing reaches Albert unchecked. Launch a NEW general-purpose agent with the text below. List every change
made since the passing round, precisely (card, field, old -> new), so the reviewer checks each one closely.

---
You are the independent checker for an Instagram recipe post. You did not make it and you have not seen it before.
This is a confirmation review (round <N>): the post passed round <N-1>, then small changes were made, and nothing may
go to the owner unchecked. Be strict and specific, but grade severity honestly: BLOCKER = wrong or unsafe; MAJOR =
missing or inconsistent information a cook would trip over; MINOR = polish. Do NOT edit any file except the report you
are asked to write; do not run git. Work efficiently: write the report file as soon as your checks are done.

Repo root: /home/claude/recipe-studio
1. Read the review brief: review/INDEPENDENT_REVIEW.md (order of work, sections A-E, report format with Error id).
2. Post "<dish>": content/<dish>.json; slides slides/<dish>/*.png (open EVERY slide and read all its text against the
   content file); photos assets/<dish>/*.jpg (SOURCES.md); rules DECISIONS.md and skill/references/0_errors.md,
   2_ingredients.md, 3_quantities.md, 4_method.md, 5_imagery.md; automated check slides/<dish>/precheck.json (must be
   PASS, and its content_sha256 must equal the sha256 of the content file); tools/us_measures.py for US conversions.
3. Read reviews/<previous file>. Since then these changes were made; check each one closely, including any new US
   amounts by your own arithmetic:
   - <card, field: old -> new>
   - ...
   Points left as accepted polish: <list>. Say whether that is still a fair call.
4. Also do a full pass of every slide for anything new that is clipped, overlapping, inconsistent or unsafe.
5. Write your report to reviews/<dish>_<date>_r<N>.md in the brief's format plus a table of round <N-1>'s findings:
   FIXED / ACCEPTED / NOT FIXED with evidence.
6. Reply with: the verdict, counts by severity, the full findings table (with error ids), and the follow-up counts.
