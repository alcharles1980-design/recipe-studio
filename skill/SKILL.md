---
name: easy-recipes-post
description: Turn a dish name into a finished Easy Recipes Made Simple Instagram carousel (photos, recipe cards, slides) using Albert's recipe-studio repo.
---

# Easy Recipes Made Simple: dish -> Instagram carousel (v0.6, 7 Dec 2026)

Use when Albert names a dish for his recipe account (@easy_recipes_simple) - "do tiramisu", "next post:
cheesecake" - or asks to change the recipes, photos or slides. The source of truth is the private repo
`alcharles1980-design/recipe-studio`: read `HANDOVER.md`, `DECISIONS.md` and `CLAUDE.md` first. This skill has one
section per part of a post; each points to its reference file with the full rules.

## Golden rules
1. **Accuracy first.** Every quantity, temperature and time must be right for a home kitchen; ratios come from the
   dish brief and are checked by `tools/validate.py`. When unsure, research two reputable sources and record them.
2. **The recipe drives the photo.** What is in the photo is in the ingredient list, and the reverse.
3. **Decided things stay decided.** DECISIONS.md (house photo style, dome on gold-rim plate, no spoon on covers,
   theme A fonts, Quick Tips, cover badges) changes only when Albert asks.
4. **Spend.** GPU runs up to $1 go ahead; above that, state the cost and wait for his yes.
5. **Phone-first reporting.** Standout first, short lines, contact sheets.
6. **Nothing is posted unchecked.** Every post passes the automated tests AND an independent agent's cross-check
   (Section 7) before it goes to Albert for publishing.
7. **Never make the same mistake twice.** `references/0_errors.md` (generated from `errors.yaml`) lists every error
   found so far with the rule that prevents it. Read it before starting; tick each stage's list as you go; after every
   review, add what was learned (Section 7 update protocol). Faster ways go in `docs/LEARNINGS.md`.

## Section 0 - Set up (once per workspace)
Attach and clone the repo (`add_repo` alcharles1980-design / recipe-studio, push), `register_repo_root`;
`pip install --break-system-packages -r requirements.txt`; Hugging Face token via the lab's key handoff
(HANDOVER.md section 4). Never ask Albert to paste a key.

## Pre-flight (every post, before Section 1) -> `references/0_errors.md`
- Read the pre-flight checklist once (about 10 minutes; it holds every lesson from earlier posts).
- At the end of each section below, run `python tools/errors.py checklist <stage>` and tick each line before its gate.
  Stages: concept (1), ingredients (2), quantities (3), method + tips (4), prompts + imagery (5), layout + copy (6),
  review (7), caption (8), process (always).
- Read `docs/LEARNINGS.md` for the fastest known way to do each step.

## Section 1 - Clarify and plan the dish -> `references/1_recipe_concept.md`
- Ask Albert only what is unclear, in one message (which exact dish, how many variations, any angle, flavours in or
  out). If he is away, take the defaults and say which.
- Write the **dish brief** `dishes/<dish>.md`: what it is, the serving form for the photos, the base formula with
  checked ratios and sources, the variation mechanics, and the **flavour table** (one row per card: flavour, change
  to base, sauce, garnish, photo look). `dishes/pannacotta.md` is the worked example.
- Variations: default 10, all different, a balanced mix, each with a distinct look; card 01 = the base flavour.
- Send Albert the flavour list before spending on photos for a new dish.
Gate: the flavour table is complete, every flavour is chemically safe for the base, every garnish is on the
"renders well" list (5_imagery 5.5) or tested, and `errors.py checklist concept` is ticked.

## Section 2 - Ingredients -> `references/2_ingredients.md`
- Generic names with the spec that matters (fat %, cocoa %, bloom, full-fat), preparation after a comma.
- Base list in a fixed order (liquids, sugar, flavouring, setting agent, its water); sauce, then garnish.
- At most 6 base lines and 4 sauce & garnish lines; names up to about 24 characters.
- Everything listed is used; everything used is listed; the photo's garnish is the listed garnish.
- Handle the traps: enzyme fruits (pineapple, kiwi, mango, papaya, figs, guava, ginger root) only tinned or
  cooked with gelatin; never boil gelatin; cool before acidic purées; chocolate firms the set.
Gate: lists complete, consistent across cards, traps handled on the card; `errors.py checklist ingredients` ticked.

## Section 3 - Quantities -> `references/3_quantities.md`
- **UK and US side by side** (D14): each line is [name, UK grams, US measure]; the US column comes from
  `python tools/us_measures.py fill content/<dish>.json` (cups / tbsp / tsp, oz for chocolate) - never by hand.
- Grams for everything weighable (liquids too), counts only where natural, `to finish` only for garnish.
- Temperatures always °C with °F; any gram figure in a step or tip gets its US measure "60 g (¼ cup)".
- Round by the table; whole grams for setting agents.
- Yield = servings x portion (panna cotta 110-130 g); sauce 20-30 g a serving.
- Ratios per dish (panna cotta: gelatin 1.1-1.4%, validator range 1.0-1.45%; chocolate 0.8-1.0% with `set_note`;
  bloom water 5x; sugar 8-11%, validator range 4-11.5%); gelatin powder / sheet conversions in a tip on card 01.
- Cover time badge: hands-on minutes + waiting time.
Gate: `python tools/validate.py content/<dish>.json` shows 0 FAIL, and every WARN is read and accepted.

## Section 4 - Method and Quick Tips -> `references/4_method.md`
- Exactly 5 steps, up to about 100 characters each, imperative, real order, temperature or cue in every heating
  step, a time for every wait, the same wording for the same action on every card.
- Set-dessert skeleton: bloom -> heat base -> off the heat, dissolve, strain -> pour into N moulds, chill -> sauce.
- Quick Tips: exactly 3, up to about 80 characters: one success tip, one ingredient tip, one finish tip; no tip
  repeated across cards; none contradicts the steps or photo.
Gate: a beginner could follow it without guessing; safety points present; `errors.py checklist method tips` ticked.

## Section 5 - Imagery -> `references/5_imagery.md`
- House style is locked (`jobs/house_style.py`): cream seamless background, 35-degree view, gold-rim coupe plate,
  the dish's serving form, sauce pool, small garnish; cover = whole dessert, no spoon, no bite.
- Shot list: master (card 01) 1792 x 896 x 3 seeds; covers 1440 x 1152 x 4 seeds; cards 02-N edited from the
  retouched clean base (Qwen-Image-Edit-2511 + Lightning, 8 steps; one batched job, 2-3 seeds each) so the whole post
  matches and no specks carry over (E62, E79).
- Write each photo plan **from the recipe** (dessert colour and texture, sauce, garnish); follow the prompt lessons.
- QA every image (form, plate, background, colour, garnish, no extra objects, no specks unless vanilla); redo with a
  new seed; send Albert the set and cover options; save the approved set to `assets/<dish>/`.
- Run: `python jobs/launch.py launch TAG jobs/studio_job.py 900 a100-large SPEC.json` (about $0.20).
Gate: `python tools/photo_check.py base <base image>` said BASE PASS before the edit run; every garnish checked at
2x against its card (`errors.py checklist imagery`); Albert has approved the set and picked the cover.

## Section 6 - Content file, check, render -> `references/6_content_file.md`
- Fill `content/<dish>.json` (copy `content/pannacotta.json`), then `python tools/us_measures.py fill` it.
- `python tools/validate.py content/<dish>.json` -> fix every FAIL.
- `python render.py content/<dish>.json` -> 12 slides at 1080 x 1440 (theme A) + contact sheet; fix any
  "STILL OVERFLOWS" by shortening text, not by shrinking the design; look at every slide.
- Upload the slides and the caption files (caption.txt, alt_text.txt, POSTING.md) to Hugging Face `recipe/posts/<dish>/`.

## Section 7 - Test and independent review (every post, mandatory) -> `references/7_review.md`
- `python -m pytest -q tests/` and `python tools/precheck.py content/<dish>.json` -> must end `PRECHECK PASS`.
- Then a **fresh agent with no shared context** (Agent tool, general-purpose, not a fork) reviews the post with
  `review/INDEPENDENT_REVIEW.md`: it opens every slide and cross-checks slides <-> content <-> photos <-> rules
  (completeness, ingredients vs method vs photo, quantities and US conversions, food safety, house rules).
- Report saved as `reviews/<dish>_<date>.md`. Fix every BLOCKER and MAJOR, re-run, re-review until PASS.
- The reviewer tags every finding with its error id from `skill/errors.yaml`, or NEW.
- **Update protocol (after every round, before fixing):** `python tools/errors.py ingest reviews/<file>.md` adds each
  tagged finding to its error's `seen`; classify every NEW one by hand (new entry with a prevent rule); where a script
  can catch it, add a validate.py rule + a test and set `check: auto`; then `python tools/errors.py md` and `check`.
- Any new kind of fault found: add a test and a validate.py rule so it is caught automatically next time.
- After any change to a passed post, run a short confirmation review (round N+1) before it goes to Albert.
- Photo findings: retake from the (retouched) clean base with a reworded prompt, or change the card's words to
  match a good photo (both are fine; the card and the photo must agree). Look at the clean base at 2x for specks
  before any edit run. MINOR photo polish may be accepted with Albert; say so in the report.
- Panna cotta: round 1 found 24 issues, round 2 15, round 3 12, round 4 PASS with 10 minor, round 5 PASS with 1 minor; `reviews/` keeps every report as the worked example.
Gate: precheck PASS + independent review PASS, both saved in the repo.

## Section 8 - Caption, hashtags, alt text, allergens -> `references/8_caption.md`
- Write `content/<dish>_caption.json`: hook (names the dish, under 125 characters), intro, 3-4 tips that match the
  cards, a save-and-send line, one question, an AI note, 5 hashtags, alt text for every slide (up to 100 characters).
- The flavour list and the allergen line are generated from the cards by `tools/caption.py` - never typed.
- `python tools/caption.py check ...` then `python tools/precheck.py content/<dish>.json` (it checks the caption and
  writes `caption.txt`, `alt_text.txt`, `POSTING.md`).
Gate: 0 FAIL; `errors.py checklist caption` ticked; the independent review's section F passed.

## Section 9 - Deliver and record
- Only after Section 7 passes: send Albert the contact sheet, the cover and one card, the review verdict, and all
  slides as files when he wants to post.
- Remind him: Instagram's AI label ON when posting.
- Commit content, dish brief, assets and docs; push. New decision -> DECISIONS.md; new lesson -> the reference file
  it belongs to; status -> HANDOVER.md.

## Keep this skill current
The repo copy (`skill/`) is the master. After each change Albert approves, update the section and its reference
file, push, and send him the updated skill package so his account copy stays in step.
