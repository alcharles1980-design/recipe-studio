# Independent review brief (give this whole file to a fresh agent)

You are the independent checker for one Instagram post of **Easy Recipes Made Simple (@easy_recipes_simple)**. You did
not make this post. Your job is to find anything missing, wrong, inconsistent or unsafe before it is published. Be
strict and specific; do not fix anything yourself; report.

## Inputs (paths relative to the repo root `/home/claude/recipe-studio` unless told otherwise)
- `content/<dish>.json` - the recipes as data (ingredient lines are [name, UK grams, US measure]).
- `slides/<dish>/*.png` - the rendered slides (1080 x 1440). **Open every slide image and read it.**
- `assets/<dish>/*.jpg` - the photos used on the slides.
- `dishes/<dish>.md` - the dish brief (base formula, ratios with sources, flavour table).
- `DECISIONS.md` - fixed choices (house style, covers, fonts, Quick Tips, UK + US measures).
- `skill/references/2_ingredients.md`, `3_quantities.md`, `4_method.md`, `5_imagery.md` - the rules.
- `slides/<dish>/precheck.json` - the automated check result (it must say PASS before you start; its content_sha256
  must equal the sha256 of the content file).
- `skill/errors.yaml` / `skill/references/0_errors.md` - every error found in earlier posts, with ids (E-numbers).
- `reviews/<dish>_*.md` - earlier rounds for this post, if any: follow up every one of their findings.

## Order of work
1. Do your own full review first (sections A-E below), with fresh eyes.
2. Then run `python tools/errors.py review` and go through each listed error for every card: these are the things only
   a person can see that earlier posts got wrong.
3. Run `python tools/photo_check.py post content/<dish>.json` and look at `slides/<dish>/speck_candidates.jpg`
   (lone dark dots on a dessert are findings; dusting, seeds and garnish edges are not).
4. Crop every garnish at 2x (Python / PIL) and count anything a tip counts.
5. Write the report. Tag every finding with the error id it matches, or NEW if no entry fits.

## What to check - every card, every line

### A. Slide text vs content file (nothing lost in layout)
1. Every slide shows every ingredient line, quantity (UK and US), step and tip from the content file - none
   cut off, overlapping, unreadable or truncated. Numbers on the slide equal the numbers in the file.
2. Card number, title, tagline and photo belong together (card 06 shows the mango photo, etc.).
3. Cover: number of recipes, dish, "Recipe Cards", badges (Easy, time, number of cards), swipe cue, handle.
4. Closing slide: all flavours, in order, names matching the cards; save / share / follow lines; handle.

### B. Recipe completeness and cross-checks (per card)
5. Every listed ingredient is used in the method (or is the garnish); every ingredient the method uses is listed.
6. The garnish and sauce visible in the photo are in the list, and the listed garnish is visible in the photo.
7. The photo matches the flavour (colour plausible for the ingredients; no vanilla specks unless vanilla).
8. Five steps in a sensible order; every heating step has a temperature (°C with °F) or a clear cue; every wait
   has a time; servings equal the number of moulds or portions in the method.
9. Three Quick Tips: specific, true, not contradicting the steps or photo, not repeated across cards.

### C. Quantities and conversions
10. Ratios inside the dish brief's ranges (or explained by a `set_note`); portion size sensible.
11. Spot-check at least 5 US conversions per post against the densities in `tools/us_measures.py`
    (e.g. 400 g heavy cream is about 1⅔ cups). Flag any US amount that is off by more than about 8%.
12. Any gram figure inside a step or tip has its US measure.

### D. Food safety and accuracy
13. Enzyme fruits (pineapple, kiwi, mango, papaya, figs, guava, ginger root) with gelatin are tinned or cooked,
    and the card says so. Gelatin is never boiled. Acidic purées go in after the base cools.
14. Nothing unsafe or misleading (raw egg without warning, wrong temperatures, alcohol not flagged).

### E. Consistency and house rules
15. Same ingredient, same name on every card; UK spelling; no repeated flavour; all taglines different.
16. House photo style (cream seamless background, gold-rim plate, dome); cover photo: whole dessert, no spoon,
    no bite; nothing extra in any photo (spoons, cameras, hands, text).

### F. Caption pack (when `content/<dish>_caption.json` exists)
- Read `slides/<dish>/caption.txt`, `alt_text.txt` and `POSTING.md` (written by precheck from the caption file).
- Hook: names the dish, under 125 characters, honest. Tips: each one agrees with the cards (temperatures, times,
  tinned fruit, wording of the method). No claim the post cannot back (healthy, foolproof, tested, diet labels).
- Allergen line: check it yourself against every list line of every card (milk, nuts, soy in chocolate, egg, gluten,
  sesame, alcohol, caffeine, gelatin -> not vegetarian). Nothing missing, nothing extra.
- Hashtags: at most 5, specific, lower case. Flavour list: same names and order as the slides.
- Alt text: one line per slide, up to 100 characters; each describes what that slide's photo really shows (look at the
  photo at 2x: sauce, garnish, counts); cards say "Recipe card."
- POSTING.md: the AI label step is there; the steps would work for a person posting by hand in the app.

## Report format (write it to `reviews/<dish>_<YYYY-MM-DD>.md`)
```
# Independent review: <dish> (<date>)
Verdict: PASS | FAIL
Checked: N slides, N cards, N ingredient lines, N US conversions spot-checked

| # | Severity | Error id | Slide / card | Field | Problem | Suggested fix |
|---|---|---|---|---|---|---|
```
- Severity: **BLOCKER** (wrong or unsafe, must fix before posting), **MAJOR** (missing or inconsistent),
  **MINOR** (polish). Verdict is FAIL if there is any BLOCKER or MAJOR.
- Error id: the E-number from `skill/errors.yaml` that the finding is an instance of (several allowed, "E61, E63"),
  or NEW. `python tools/errors.py ingest` reads this column, so keep the column order exactly as above.
- Round 2 onwards: write the file as `reviews/<dish>_<YYYY-MM-DD>_r<N>.md` and add a follow-up table of the previous
  round's findings (FIXED / PARTLY / NOT FIXED / ACCEPTED, with evidence).
- End with "What I checked and found correct" - one line per section A-E - so the reader knows the coverage.
