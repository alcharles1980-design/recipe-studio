---
name: easy-recipes-post
description: Turn a dish name into a finished, independently reviewed Easy Recipes Made Simple Instagram carousel (photos, recipe cards, slides, caption, hashtags, alt text) using Albert's recipe-studio repo.
---

# Easy Recipes Made Simple: dish -> Instagram carousel (v0.9, 8 Dec 2026)

Use when Albert names a dish for his recipe account (@easy_recipes_simple) - "do tiramisu", "next post:
cheesecake" - or asks to change the recipes, photos, slides or caption. The source of truth is the private repo
`alcharles1980-design/recipe-studio`: start at `AGENTS.md`, then `HANDOVER.md` (status, open questions), `DECISIONS.md`
and `CLAUDE.md`. This skill has one section per part of a post; each points to its reference file with the full rules.
The first post (10 Panna Cotta Variations) is the worked example for every step.

## Golden rules
1. **Accuracy first.** Every quantity, temperature and time must be right for a home kitchen; ratios come from the
   dish brief and are checked by `tools/validate.py`. When unsure, research two reputable sources and record them.
2. **The recipe and the photo agree.** What is in the photo is in the ingredient list and the tips, and the reverse.
3. **Decided things stay decided.** DECISIONS.md (house photo style, dome on gold-rim plate, no spoon on covers,
   theme A fonts, Quick Tips, cover badges, UK + US measures) changes only when Albert asks.
4. **Spend.** GPU runs up to one US dollar go ahead; above that, state the cost and wait for his yes. Every job has
   a timeout. (Never write a dollar sign before a digit in this file: the skill tool replaces it with the user's words.)
5. **Phone-first reporting.** Start each message with one line naming the chat's objective and the current task;
   standout first, short lines, contact sheets.
6. **Nothing reaches Albert unchecked.** Tests + precheck PASS AND an independent fresh-agent review PASS (Section 7).
7. **Never make the same mistake twice.** `references/0_errors.md` (generated from `errors.yaml`: 168 errors, every
   review finding filed) lists every mistake so far with the rule that prevents it. Read it before starting; tick each
   stage's list as you go; after every review, file what was learned (Section 7). Faster ways: `docs/LEARNINGS.md`.
8. **Generate, don't type.** US measures (`us_measures.py fill`), the caption's flavour list and allergen line
   (`caption.py`), the posting steps and the alt-text file are generated from the cards, so they cannot drift.
9. **Deliver on PASS.** A review that passes with only MINOR findings is a pass: deliver it as reviewed, and file the
   minors (catalogue + HANDOVER backlog). Any change after the last PASS needs another confirmation round.

## Section 0 - Set up (once per workspace)
Attach and clone the repo (`add_repo` alcharles1980-design / recipe-studio, push), `register_repo_root`;
`pip install --break-system-packages -r requirements.txt`; Hugging Face token via the lab's key handoff (any other
tool or person: `hf auth login`; HANDOVER.md section 4). Never ask Albert to paste a key. Then
`python -m pytest -q tests/` - everything green before you start. After a workspace restart, re-check files and job
status before redoing anything (background waits are gone).

## Section S - Pick up and hand off (every chat)
**One post per chat.** A long chat gets summarised and costs more tokens on every turn; the repo, not the chat, holds
the state, so a fresh chat loses nothing.

**Picking up (first thing in any new chat, or after a restart):**
1. Workspace not set up yet: Section 0. Then `cd recipe-studio && git pull`.
2. `python tools/session.py start` (read-only): git state, HANDOVER's "Now" block, posts not yet delivered with their
   next action, GPU jobs launched but not fetched (`jobs/JOBS.tsv`), open questions for Albert.
3. Read HANDOVER section 0 "Now", then `references/0_errors.md` (pre-flight below). Mid-post:
   `python tools/session.py status <dish>` lists each stage from the files it leaves behind (brief, spec, picked
   photos, content, caption, precheck freshness, review rounds, delivery) and the next action. Trust it over memory.
4. An unfetched job: `python jobs/launch.py status JOB`, then `fetch TAG results`; never relaunch a job before checking.
5. A review that was running when the chat ended: look for its report in `reviews/`; if it is missing, launch the
   round again (a stopped reviewer writes nothing). Never run two reviewers on the same round.
6. Tell Albert in one line where you picked up ("Fried rice: round 2 fixes in, starting review round 3").

**Handing off (at every stage gate, before a long wait, and before you stop):**
1. Rewrite HANDOVER section 0 "Now": updated time, current post and stage, next action, waiting on Albert, jobs in
   flight, the last message sent to him. Keep it under 12 lines; history goes in section 2 and the backlog.
2. Anything asked of Albert goes into HANDOVER 2a; his answer becomes a D-row in DECISIONS.md the same turn.
3. `python tools/session.py end` until it says HAND-OFF READY (tests, error catalogue, PROMPTS.md, fresh precheck,
   no unfetched job, committed and pushed, skill package rebuilt after any skill change).
4. When the chat is getting long or Albert switches chats, say so and give him this line to paste in the new chat:
   "Use the easy-recipes-post skill. Pick up recipe-studio from HANDOVER's Now block."

**Model and effort (recommended 8 Dec 2026; Albert switches the chat's model himself):** Sonnet 5.5 at Medium for a post
in a serving form we already have (the scripts carry the precision); Sonnet 5.5 at High or Opus 5.5 at Medium for a new
serving form (new photo style, new food-safety research); the independent reviewer (Section 7) on Opus 5.5 at High,
the step where judgement matters most. Max and extra-high are not needed for this work. Save tokens by viewing contact
sheets and 2x crops rather than slide after slide.

## Pre-flight (every post, before Section 1) -> `references/0_errors.md`
- Read the pre-flight checklist once (about 10 minutes; it holds every lesson from earlier posts).
- At the end of each section below, run `python tools/errors.py checklist <stage>` and tick each line before its gate.
  Stages: concept (1), ingredients (2), quantities (3), method + tips (4), prompts + imagery (5), layout + copy (6),
  review (7), caption (8), process (always).
- Read `docs/LEARNINGS.md` (fastest known way per step) and `docs/WORKFLOW.md` (the runbook with exact commands).
- Check HANDOVER "Open questions for Albert": answer-dependent work waits for his answer.

## Section 1 - Clarify and plan the dish -> `references/1_recipe_concept.md`
- Ask Albert only what is unclear, in one message (which exact dish, how many variations, any angle, flavours in or
  out). If he is away, take the defaults and say which.
- **A dish that is not a dome in a sauce pool** (tiramisu, cheesecake, mousse in glasses): the house style locks the
  dome and the pool (D4-D6). Ask Albert how it should look before any spend (HANDOVER open question 1). Desserts
  in a glass already have a form: `GLASS` / `KEEP_GLASS` in `jobs/house_style.py` (mousse, D20; 5_imagery 5.5b).
- Write the **dish brief** `dishes/<dish>.md`: what it is, the serving form for the photos, the base formula with
  checked ratios and sources, the variation mechanics, and the **flavour table** (one row per card: flavour, change
  to base, sauce, garnish, photo look). Add the dish's ratio RULES to `tools/validate.py` (a missing rule FAILs, E03).
- Variations: default 10, all different, a balanced mix, each with a distinct look; card 01 = the base flavour.
- Garnishes from the render list (`references/5_imagery.md` 5.5a); anything new is tested with 3 seeds first (E01).
- Send Albert the flavour list before spending on photos for a new dish.
Gate: the flavour table is complete, every flavour is chemically safe for the base, every garnish renders, and
`errors.py checklist concept` is ticked.

## Section 2 - Ingredients -> `references/2_ingredients.md`
- Generic names with the spec that matters (fat %, cocoa %, bloom, full-fat), preparation after a comma, the same
  name on every card and in the method (SYNONYMS in validate.py).
- Base list in a fixed order (liquids, sugar, flavouring, setting agent, its water); sauce, then garnish.
- At most 6 base lines and 4 sauce & garnish lines; names up to about 24 characters (shorten the name, not the prep).
- Everything listed is used; everything used is listed; everything on top in the photo or a tip has a line.
- A purée the cook makes gets a "Blend N g (US) fruit" tip sized for the sieve's loss (FRUIT_YIELD).
- Food-safety traps: enzyme fruits (pineapple, kiwi, mango, papaya, figs, guava, ginger root) only tinned or cooked
  with gelatin; never boil gelatin; cool before acidic purées; chocolate firms the set; **raw egg** only pasteurised or
  cooked to 70 °C (validate FAILs, E58); **alcohol** needs an alcohol-free swap in a tip (E59).
Gate: lists complete, consistent across cards, traps handled on the card; `errors.py checklist ingredients` ticked.

## Section 3 - Quantities -> `references/3_quantities.md`
- **UK and US side by side** (D14): each line is [name, UK grams, US measure]; the US column comes from
  `python tools/us_measures.py fill content/<dish>.json` (cups / tbsp / tsp, oz for chocolate) - never by hand. An
  unknown ingredient raises: add its density from King Arthur or USDA, specific names above general ones.
- Grams for everything weighable (liquids too), counts only where natural, `to finish` only for to-taste garnish (a
  counted garnish gets its count in a tip: "4 on each").
- Temperatures always °C with °F; any gram figure in a step or tip gets its US measure "60 g (¼ cup)", taken from
  `us_measure()`.
- Round by the table; whole grams for setting agents. Yield = servings x portion (panna cotta 110-130 g).
- Ratios per dish (panna cotta: gelatin 1.1-1.4%, validator range 1.0-1.45%; chocolate 0.8-1.0% with `set_note`;
  bloom water 5x; sugar 8-11%, validator range 4-11.5%); gelatin powder / sheet conversions in a tip on card 01.
- Cover time badge: hands-on minutes + waiting time.
Gate: `python tools/validate.py content/<dish>.json` shows 0 FAIL; every WARN fixed or listed in the content file's
`accepted_warnings` with its reason (precheck fails any other warning).

## Section 4 - Method and Quick Tips -> `references/4_method.md`
- Exactly 5 steps, up to about 110 characters each, imperative, real order, temperature or cue in every heating
  step, a time for every wait (the sauce step ENDS with "cool N minutes"), the same wording for the same action on
  every card; liquids into caramel are "steaming" and go in "slowly".
- Set-dessert skeleton: bloom -> heat base -> off the heat, dissolve, strain -> pour into N moulds, chill -> sauce.
- Quick Tips: exactly 3, up to about 80 characters: one success tip, one ingredient tip, one finish tip; no tip
  repeated across cards; none contradicts the steps or the photo; name the component a tip means.
Gate: a beginner could follow it without guessing; safety points present; `errors.py checklist method tips` ticked.

## Section 5 - Imagery -> `references/5_imagery.md`
- House style is locked (`jobs/house_style.py`): cream seamless background, 35-degree view, gold-rim coupe plate,
  the dish's serving form, sauce pool, small garnish; cover = whole dessert, no spoon, no bite.
- Order of jobs (`jobs/spec_<dish>.py`; one batched job each, timeout always set):
  1. `--masters-only`: master (card 01) 1792 x 896 x 3 seeds + covers 1440 x 1152 x 4 seeds -> Albert picks.
  2. `--clean-only --from <MASTER>` (upload the master PNG with the spec): the clean base.
  3. Retouch its specks: `tools/retouch.py ... --auto --log assets/<dish>/RETOUCH.json`; then
     `python tools/photo_check.py base results/00_clean_r.png` must say BASE PASS (E62).
  4. `--from-image 00_clean_r --seeds 1,2,3`: every flavour from the retouched base (Qwen-Image-Edit-2511 +
     Lightning 8 steps; about 14 s an edit, 3 min model load - put every retake and wording variant in one job).
     Seed 0 corrupted every frame from the glass base: start at 1, and run
     `python tools/photo_check.py edits results/<tag>/edits` after every edit job (E131).
  5. Retouch picks straight from the job's PNG into `assets/<dish>/` (never via /tmp): `--spot`, `--ellipse`, or a
     `--despeckle X0,Y0,X1,Y1` box for a mousse the model filled with flecks; every retouch logged (E70, E132).
- Write each photo plan from the recipe; use the tested wording in 5.5 (size garnish against the top, "smooth all
  over", "lying flat"; no negations, no camera words, "dollop" not "spoonful").
- Pick at 2x: garnish identity, count, size, dusting only on top, nothing stray, no brand design on packaged foods,
  no seed-like dots in a smooth mousse (E60-E68, E132-E134). After two failed retakes, change the garnish or the
  card's words to match a good photo - never leave them disagreeing; if neither works, ask Albert (HANDOVER 2a).
  Often the photo shows a simpler true recipe (unsieved fruit, 4 cubes, crumbs on top): change the card.
- Record every pick in `assets/<dish>/SOURCES.md` (job, image, base, retouch); specs stay in `jobs/`.
Gate: BASE PASS before the edit run; every garnish checked at 2x against its card (`errors.py checklist imagery`);
Albert has approved the set and picked the cover.

## Section 6 - Content file, check, render -> `references/6_content_file.md`
- Fill `content/<dish>.json` (copy `content/pannacotta.json`), then `python tools/us_measures.py fill` it (it writes
  only when something changed - never run writing commands while a review is running, E128).
- `python tools/validate.py content/<dish>.json` -> fix every FAIL; fix or accept every WARN.
- `python tools/photo_check.py post content/<dish>.json` -> look at `slides/<dish>/speck_candidates.jpg`.
- `python render.py content/<dish>.json` -> 12 slides at 1080 x 1440 (theme A) + contact sheet; fix any
  "STILL OVERFLOWS" by shortening text, not by shrinking the design; look at every slide.

## Section 7 - Test and independent review (every post, mandatory) -> `references/7_review.md`
- `python -m pytest -q tests/` and `python tools/precheck.py content/<dish>.json` -> must end `PRECHECK PASS`
  (precheck also checks the caption pack once it exists).
- Then a **fresh agent with no shared context** (Agent tool, general-purpose, never a fork) reviews the post with the
  saved prompt `review/prompts/full_review.md` (round 1 and every re-review after a FAIL) or
  `review/prompts/confirmation_review.md` (after any change to a passed post; list every change precisely). It
  follows `review/INDEPENDENT_REVIEW.md` (sections A-F) and writes `reviews/<dish>_<date>[_rN].md`.
- While it runs, prepare the delivery files; do not change the post under review.
- **Update protocol (after every round, before fixing):** `python tools/errors.py ingest reviews/<file>.md` files each
  tagged finding; classify every NEW one in `skill/errors.yaml` (a prevent rule; a validate/caption rule + a test
  tagged with its id where a script can see it); `python tools/errors.py md` and `check`; tests green.
- Fix every BLOCKER and MAJOR and the cheap MINORs, re-run, re-review. Stop on PASS (golden rule 9).
- After a big process change, or before a new dish: a cold-start audit with `review/prompts/handover_audit.md`.
- Panna cotta history: slides 24 -> 15 -> 12 -> 10 -> 1 -> 0 findings (PASS from round 4); caption pack 8 -> 4 -> 3
  -> 1 (PASS from round 8). Mousse (slides + caption together): 24 -> 11 -> 5 (PASS in round 3), one confirmation
  round. `python tools/errors.py metrics` shows it; the goal is a first-round PASS. Most mousse findings were method
  physics (base too hot for the fold, liquid too cool to melt chocolate) and words left behind by a change: after
  any change, grep the card for the old word.
Gate: precheck PASS + independent review PASS, both saved in the repo.

## Section 8 - Caption, hashtags, alt text, allergens -> `references/8_caption.md`
- Write `content/<dish>_caption.json`: hook (names the dish, under 125 characters), one-line intro, 3-4 tips written
  from the cards' own steps and tips (keep their alternatives and hedges, E108), a save-AND-send line, one question,
  "Photos are AI-generated.", 5 hashtags (dish, dish + recipe kind, dessert kind, method, cuisine), and alt text for
  every slide (up to 100 characters, written from the photo at 2x; cards end "Recipe card."; the cover gives its time).
- Generated by `tools/caption.py` - never typed: the flavour list, the allergen line (UK FSA 14 + gelatin "not
  vegetarian" + caffeine incl. dark chocolate + alcohol), `alt_text.txt` and `POSTING.md` in pick order.
- A new ingredient: check its allergens come out right (`caption.allergens`), and add a rule + test if not.
- `python tools/caption.py check ...` then `python tools/precheck.py content/<dish>.json` (writes `caption.txt`,
  `alt_text.txt`, `POSTING.md` into `slides/<dish>/`).
Gate: 0 FAIL, 0 unaccepted WARN; `errors.py checklist caption` ticked; the review's section F passed.

## Section 9 - Deliver and record
- Only after Section 7 passes. Upload to Hugging Face `recipe/posts/<dish>/`: the slides, contact sheet,
  precheck.json, caption.txt, alt_text.txt, POSTING.md (`allow_patterns` with `*.txt`, `*.md`).
- Send Albert, as file cards: the 12 slide PNGs (to save to his gallery), caption.txt, alt_text.txt, POSTING.md; and in
  the message: the verdict in one line, the caption in a code block (easy to copy on a phone), and the short posting
  steps - pick the slides by their printed titles in order (a tap also selects; tap again to unselect), check the 3:4
  preview, alt text "Pick 1" into the 1st picture and so on, **AI label ON** before Share.
- Ask for the post link; after 48 hours read saves, shares (sends) and reach.
- Commit content, caption, dish brief, assets and docs; push. New decision -> DECISIONS.md; new request ->
  `docs/ALBERT_REQUESTS.md`; new lesson -> its reference file + `docs/LEARNINGS.md`; status and backlog -> HANDOVER.md.

## Keep this skill current
The repo copy (`skill/`) is the master. After each change: update the section and its reference file,
`python tools/errors.py md`, `python tools/prompts_doc.py`, tests green; then rebuild the package (WORKFLOW step 9:
SKILL.md, references/, errors.yaml, dishes/, review/ incl. prompts, docs/ AGENTS + WORKFLOW + LEARNINGS +
INSTAGRAM_RULES, zipped under `easy-recipes-post/`) and send it to Albert so his account copy stays in step.

Version history: v0.9 (8 Dec 2026, night) Section S pick-up and hand-off (`tools/session.py start | status | end`,
HANDOVER "Now" block, `jobs/JOBS.tsv`), one post per chat, model and effort; v0.8 (7 Dec 2026, night) desserts in a glass (mousse), corrupted-frame check, despeckle
retouch, US spoon steps 1¼ / 1¾ tsp and the 10% rule, caption_name, cooling cue before a fold, stone-fruit and
kept-back-component rules (E130-E143); v0.7 (7 Dec 2026, evening) caption pack, delivery steps, review stop rule, photo job modes, retouch
log, raw egg / alcohol rules; v0.6 error catalogue and hand-over for any agent; v0.5 independent review gate.
