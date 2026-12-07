# Independent review: pannacotta (2026-12-07, round 6, confirmation)
Verdict: PASS
Checked: 12 slides, 10 cards, 96 ingredient lines, 34 US conversions spot-checked
Findings: 0 BLOCKER, 0 MAJOR, 0 MINOR. Round 5 follow-up: 1 FIXED, 0 NOT FIXED. Accepted photo polish (rounds 4-5): 4 still fair, 1 borderline (card 05 coconut; a retake is recommended).

Precheck: `slides/pannacotta/precheck.json` says PASS (0 fails; 1 warning: card 02 gelatin 0.91%, now covered by the
content file's `accepted_warnings`, so the gate does not turn it into a fail). Its `content_sha256`
(7e6d770b...935358cb) equals `sha256sum content/pannacotta.json`. File times (ET): photos and SOURCES.md 04:05:25
(unchanged since round 5), content 05:15:04, slides 05:15:12-15, precheck 05:15:16. Every slide was rendered from the
current content. The current `tools/validate.py` (read-only) gives 0 FAIL and 1 WARN (the accepted one), and
`precheck.unaccepted()` on that output returns nothing. `tools/us_measures.py show` reproduces every stored US value.
`pytest tests/` (no cache) gives 64 passed. See the gate note below.

The two changes are right, and nothing else on the slides changed or broke. Nothing is wrong, unsafe or missing, so this is a PASS.

| # | Severity | Error id | Slide / card | Field | Problem | Suggested fix |
|---|---|---|---|---|---|---|

No findings.

## The changes since round 5, checked one by one
### Card 08 (Raspberry), Quick Tip 1
- **Slide 09, cropped at 2x:** "Blend 220 g (1¾ cups) raspberries, fresh or frozen; sieve for the purée." It matches the
  content file word for word, sits on one line inside the panel and is not clipped. The ¾ glyph renders, and the number
  stays with its unit.
- **US amount, my own arithmetic:** 220 g ÷ 120 g a cup (the tool's King Arthur density) = 1.83 cups, so 1¾ cups is 4.5%
  under. At USDA's 123 g a cup it is 1.79 cups (2.2%). Both are well inside 8%. `us_measure('Raspberries', '220 g')`
  also gives 1¾ cups, and the density matches the sauce line (150 g = 1¼ cups).
- **Does 220 g give the base's 150 g of sieved purée?** It needs 150 ÷ 220 = 68% of the fruit to pass the sieve.
  - The best weighed home figure is Rose Levy Beranbaum's (The Baking Bible, raspberry sauce): a 340 g bag of frozen
    raspberries gives about 128 g of juice plus 113 g of sieved purée, which is 241 g (71%). At 71%, 220 g gives about
    156 g. Blending first, as the tip says, frees more pulp than pressing whole thawed berries does.
  - validate.py's FRUIT_YIELD (0.70) gives 154 g.
  - At the bottom of round 5's 65-80% range it would be 143 g, 7 g short. That makes a slightly firmer set, which no
    cook would notice.
  - Joy of Baking's gentler method (thawed berries pressed gently with a spoon, no blender) yields much less: about ¾ cup
    including 50 g of sugar. That shows why the tip's "Blend" matters; the tip has it.
  - So 220 g is enough, with a small margin. This change is correct.
- **Knock-on:** no other line depends on it. The dish brief gives no fruit weight, so no old 180 g is left in the
  docs (E113). The 180 g in E19's text in `skill/errors.yaml` / `0_errors.md` is the error's history, which is correct.

### `accepted_warnings` (content file only)
- **Not on any slide:** none of the 12 slides shows it.
- **How the gate reads it:** its `match` text, "card 02: gelatin 0.91%", is part of the warning validate.py prints, so
  `precheck.unaccepted()` lets that one warning through and nothing else. If card 02's gelatin changes, the text
  changes and the gate fails again, which is the right behaviour (E93).
- **"Dark chocolate firms the set":** true. 100 g of 70% chocolate puts roughly 40 g of cocoa butter plus the cocoa
  solids into the base, and both firm in the fridge. The dish brief and 3_quantities 3.4 give 0.8-1.0% gelatin for
  chocolate cards. 7 g in a 772 g base is 0.91%, inside that range. Card 02's set_note and tip 1 say the same.
- **"Checked by reviews 1-5":** true in substance.
  - Rounds 2-5 each recorded 0.91% as covered by its set_note (line 6 of r2, r3, r4 and r5).
  - Round 1 also accepted card 02's low gelatin, but it saw 0.85%: the base was 822 g, before the milk was trimmed.
  - The wording is fine. If an exact record is wanted: "reviewed in rounds 1-6 (0.85% in round 1, before the milk trim)".
    This is not a finding.

## Accepted photo polish from rounds 4-5: is accepting it still fair?
- **Coconut (card 05, E61): borderline.**
  - At 2x the strands are plump, crinkled and pale beige, and they read as instant-noodle bits or vermicelli.
  - On slide 06 at its own size they still look crinkly rather than like fine shreds, and paler than tip 2's "until golden".
  - Nothing on the card is wrong, so it stays polish, not a counted finding. Accepting it is Albert's call.
  - I recommend the retake with the 5.5 wording before posting (about $0.20, under the $1 limit).
- **Matcha dust (card 07, E68): fair.** On top it is a dense, cratered coat, and fine dots run down the upper third of the
  sides. At phone size it reads as a sifted matcha top.
- **Bean size (card 04, E63): fair.** Each bean is about a quarter of the top's width. That is realistic: a coated bean is
  about 1.2-1.5 cm and the top about 5-6 cm. There are 4 beans (= tip 3), and the cocoa stays on the top.
- **Card 01 / cover shard flecks (E66): fair.** At 2x the pale round flecks read as sesame or nut brittle, more on the
  cover than on card 01.
  - There is no safety issue: the recipe has no nuts or sesame, and the cover is Albert's pick (D8).
  - The caption's allergen line must stay exact (E100).
- **Card 02 shard surface (E64): fair.** At 2x it is scratched, with a few reddish flecks, and reads as rustic snapped
  chocolate. No mark reads as a letter or a logo.

## Full pass of every slide (step 4)
- **Nothing new is clipped, overlapping, inconsistent or unsafe.**
- **Speck scan:** `photo_check.post` writes into `slides/pannacotta/`, so I ran `photo_check.specks()` with its crop
  sheet sent to /tmp. `speck_candidates.jpg` was not touched. Results:
  - 02, 03 and 05-09: 0 candidates.
  - 04: 3 candidates. One is a cocoa grain at the rim. Two are pin-point dots on the highlight band, visible only at 4x.
  - 10: 1 candidate, a blueberry edge.
  - 01 (vanilla, skipped by the tool): its candidates are seed flecks, which are expected.
  - None is a lone speck at phone size.
- **Garnish counts at 2x:**
  - 02: 4 shards (= tip 2).
  - 04: 4 beans (= tip 3).
  - 08: 2 raspberries and mint.
  - 07: one flat white chocolate piece.
  - 10: about 7 blueberries on top and mint.
  - 03: a few halved pistachios. 30 g is about 5 g a serving, so the photo's amount fits.
- **Closing slide:** no thumbnail garnish is clipped (E69).

## Gate note (process, not a post finding)
While I was reviewing, these files changed: `tests/test_checks.py` (05:16:07 and 05:18:36) and `tools/validate.py`,
`tools/photo_check.py` and `tests/test_photo_check.py` (05:16:29).
- My first pytest run, at about 05:16:40, gave 4 failed and 59 passed. The failing cases were E03, E58, E41 and E59 in
  test_checks.py, while that file was being edited. The rerun at about 05:19 gave 64 passed.
- `precheck.json` (05:15:16) was made before validate.py's last change. The current validate.py gives the same result, so
  the verdict holds.
- When the tool edits are finished, re-run `python -m pytest -q tests/` and `python tools/precheck.py
  content/pannacotta.json`. Then the recorded gate matches the final tools; the content hash will not change.

## Round 5 follow-up (reviews/pannacotta_2026-12-07_r5.md)
| R5 # | Round-5 problem (short) | Status | Evidence now |
|---|---|---|---|
| 1 | Card 08 tip 1: 180 g raspberries is too little for 150 g of sieved purée (E19) | FIXED | Slide 09 and the content file read "Blend 220 g (1¾ cups) raspberries, fresh or frozen; sieve for the purée." 1¾ cups is right (1.83 cups, 4.5%). At a 70-71% yield, 220 g gives about 154-156 g. |

## What I checked and found correct
- **A. Slide text vs content file:**
  - I opened all 12 slides and read every list, method and tips panel against `content/pannacotta.json`. I cropped the
    changed tip and the card 08 sauce list at 2x.
  - That covers 96 ingredient lines (UK and US), 50 steps and 30 tips. All are present and identical to the file, and none
    is clipped, overlapping or truncated. Every tip fits on one line, and the longest steps wrap to three lines inside the
    column.
  - "Serves 6" and the UK / US labels are on every card. Counts and "to finish" are shown once, across both columns.
  - Card number, title, tagline and photo belong together, from slide 02 = 01 Vanilla to slide 11 = 10 Blueberry.
  - Cover: "10", PANNA COTTA / Variations, the RECIPE CARDS pill, the subtitle, the badges Easy / 25 min + 6 h to set /
    10 Recipes, the swipe cue with its arrow, and the handle.
  - Closing: all 10 thumbnails in order, named by each card's `short`, with the heading, the save / share / follow lines
    and the handle.
- **B. Recipe completeness:**
  - Every listed item is used in its method or is a garnish that a tip counts or describes. Every ingredient a method
    names is listed.
  - The garnish in each photo matches its lines:
    - 01: one shard with salt.
    - 02: 4 shards with salt.
    - 03: halved pistachios.
    - 04: 4 coated beans with cocoa.
    - 05: toasted coconut.
    - 06: mango cubes and mint.
    - 07: a white chocolate piece and matcha.
    - 08: 2 raspberries and mint.
    - 09: a seeded dollop.
    - 10: blueberries and mint.
  - Colours are plausible. Vanilla specks appear only on 01 and the cover.
  - Every card has 5 steps in working order. Every base heats to "80–85 °C (176–185 °F). Do not boil." Each has a
    10-minute bloom, a chill of 6 hours or overnight, and 6 moulds of 120 ml (½ cup) = Serves 6.
  - Every hot sauce ends with its cooling time. Every card has 3 tips; none is repeated across cards, and none
    contradicts a step.
- **C. Quantities and conversions:**
  - Base totals are 724-780 g, so portions are 120.7-130.0 g. Gelatin is 1.18-1.30% (02 is 0.91% and 09 is 1.07%, both
    with set_notes). Bloom water is 5x the gelatin on all 10, and sauces are 150-212 g.
  - I worked out 34 US amounts myself (densities from `tools/us_measures.py`, tsp = 1/48 cup). All are within 8%:
    - The largest errors are lemon juice 10 g = 2.14 tsp -> 2 tsp (6.7%), sugar 40 g = 9.6 tsp -> 3 tbsp (6.3%), and
      chocolate 60 g = 2.12 oz -> 2 oz (5.5%).
    - Examples: raspberries 220 g -> 1¾ cups (4.5%); cream 350 g -> 1½ cups (2.0%); milk 180 g -> ¾ cup (1.7%); mango
      purée 150 g -> ½ cup + 2 tbsp (4.2%); coconut milk 100 g -> ⅓ cup + 1 tbsp (4.6%); gelatin 8 g -> 2¾ tsp (0.3%);
      matcha 8 g -> 1 tbsp + 1 tsp (0%); blueberries 200 g (tip) -> 1¼ cups (3.1%); espresso 120 g (tip) -> ½ cup (1.2%).
  - Every gram figure in a step or tip carries its US measure: 9 g (1 tbsp), 120 g (½ cup), 220 g (1¾ cups),
    200 g (1¼ cups).
- **D. Food safety:**
  - Mango is tinned in the base and the coulis, and the card says so. The fresh cubes are diced just before serving.
  - Gelatin always goes in off the heat, and nothing is boiled after it.
  - The mango, raspberry and blueberry purées go in after 5 minutes' cooling. Raspberry and blueberry are not enzyme
    fruits, so raw purée is fine.
  - Every caramel says "slowly", with steaming liquids, and card 04 also has the spitting tip.
  - Matcha is never heated above 85 °C.
  - No raw egg, no alcohol.
  - The caption, which was not given to me, still needs: allergens (milk; pistachio on card 03; soy lecithin, which most
    chocolate and coated beans contain), "contains gelatin, not vegetarian", and the AI label.
- **E. Consistency and house rules:**
  - Ingredient names are the same on every card, and each method uses its list's words.
  - UK spelling throughout. All 10 flavours, short names, taglines and garnishes are different.
  - Theme A fonts and "Quick Tips" on every card.
  - Every photo has the cream seamless background, the same angle and light, the ivory coupe with its thin gold rim, and
    the dome in a glossy pool.
  - No spoons, hands, cameras, props or text. The cover is the whole dessert, untouched.
