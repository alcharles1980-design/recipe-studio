# Independent review: spaghetti (2026-12-07, round 3 - confirmation)
Verdict: PASS
Checked: 12 slides, 10 cards, 72 ingredient lines, 72 US amounts checked against tools/us_measures.py (all stored = computed) and 16 by my own arithmetic (including the 4 amounts in steps)
Findings: 0 BLOCKER, 0 MAJOR, 6 MINOR

Standout:
- **All round-2 changes are in, read correctly on the slides, and nothing is clipped.** I re-rendered the post in a
  scratch copy of the repo (/tmp, so no repo file changed). The 12 slides, caption.txt, alt_text.txt, POSTING.md and
  speck_candidates.jpg came out byte-identical to the ones in slides/spaghetti/.
- **The gate is clean.**
  - precheck.json: PASS, 0 fails, 0 warnings. content_sha256 be9751eb...64b9eb = sha256(content/spaghetti.json).
    caption_sha256 5d667c3c...6a7674 = sha256(content/spaghetti_caption.json). The slides are newer than the content file.
  - In the scratch copy: pytest 105 passed; validate.py 0 FAIL, 0 WARN; caption.py check 0 FAIL, 0 WARN (caption 1,331
    characters, hook 76); precheck PASS, the same as the stored file apart from its time; errors.py check: 127 errors,
    171 findings classified; docs/PROMPTS.md is current.
- **The cooking point most worth a fix (#1):** bolognese and arrabbiata are now seasoned, but with "a pinch of the salt"
  and no taste cue. A pinch (about 0.4 g) is roughly a tenth of what about 1 kg of ragù needs, so a cook who follows the
  card exactly still serves a flat sauce, which was round 2's complaint. E151's own example wording ("and a pinch of the
  salt") teaches this.
- **Other small text fixes:**
  - Aglio e olio has its heat back but no "add pasta water as it tightens" cue (#2, E152).
  - Cacio e pepe step 3 says "Tip in the spaghetti" without saying where (#3).
- **Accepted photo looks (HANDOVER 2a question 7): still a fair call.** Every photo reads as the right dish at phone size
  and on the closing grid, and none shows a wrong ingredient. The flaws only show at 2x, and four retakes each have not
  cleared them. Two points are missing from the question Albert sees, though (#5):
  - The cacio e pepe and carbonara strands show no creamy or silky coat, although their taglines promise one. These are
    the weakest two.
  - The cover has black flecks on a marinara that has no pepper.

| # | Severity | Error id | Slide / card | Field | Problem | Suggested fix |
|---|---|---|---|---|---|---|
| 1 | MINOR | E151 | slides 03, 04 / cards 02 Bolognese, 03 Arrabbiata | Step 3 (02), step 2 (03) | The seasoning is now "a pinch of the salt" with no taste cue. A pinch is about 0.4 g of fine salt. Card 02 cooks about 1 kg of sauce (500 g mince, 120 g milk, 400 g tomatoes, onion, carrot), and card 03 cooks 800 g of tomatoes. Usual seasoning is several grams, so a cook who follows the card exactly still serves an under-seasoned sauce, which was round 2 #3's point. Card 01 adds the cue ("Taste at the end; add a pinch ... if it needs it"); cards 02 and 03 do not. Separately, card 02's 45-minute simmer has no heat word or end cue. Card 03 has "until thick" and card 01 "stirring now and then". The cause is E151's prevent text, which gives "and a pinch of the salt" as its example. | Card 02 step 3: "Add the milk; simmer until almost gone. Add the tomatoes; simmer gently 45 minutes; salt to taste." (98). Card 03 step 2: "Add the tomatoes, crushed by hand; simmer 15 minutes, until thick; salt to taste." (81). Change E151's example in skill/errors.yaml (and so 0_errors.md) to "salt to taste" / "taste and add salt". Re-run precheck for a render warning (E154). |
| 2 | MINOR | E152 | slide 10 / card 09 Aglio e Olio | Step 4 | Half fixed. The toss now has its heat ("over a medium heat"), but E152 also asks for the rescue cue: add pasta water as the sauce tightens. 130 ml of the 250 ml kept is never mentioned again. Over a medium heat for up to 2 minutes, 120 ml of water boils off, and the oil separates and turns greasy, the classic aglio failure. Then the step's own cue ("cloudy and clings") never comes. Cacio e pepe, alfredo and mushroom all say "with pasta water". | "Toss the spaghetti over a medium heat for 1–2 minutes, adding pasta water, until the sauce is cloudy and clings." (about 105). Or keep step 4 and change tip 2 to "Toss hard, adding pasta water: the oil and starchy water turn into the sauce." |
| 3 | MINOR | NEW | slide 08 / card 07 Cacio e Pepe | Step 3 | "Tip in the spaghetti and 120 ml (½ cup) pasta water; toss over a low heat for 1 minute." It names no destination, and the step before it is about the pot of boiling water. A beginner will most likely guess the pepper pan, but it is the only card whose toss step leaves the vessel unsaid ("in the sauce", "in the guanciale pan", "in the pan"). | "Tip the spaghetti into the pan with 120 ml (½ cup) pasta water; toss over a low heat for 1 minute." (98). |
| 4 | MINOR | E151 | skill/references/4_method.md 4.3; skill/errors.yaml E151 | Rule wording | The rule says "Every savoury sauce says when to season it from the listed salt". Cards 05-09 (carbonara, alfredo, cacio e pepe, pesto, aglio e olio) never mention seasoning. That is right for them: their salt comes from the guanciale, the cheese and the pasta water (05 and 07 deliberately use 10 g), and caption tip 3 says to taste first. Read literally, though, the rule fails them. The next agent will either flag them or add salt they do not need. | Narrow the rule: "Every cooked savoury sauce that gets no salt from cheese, cured meat or anchovy says when to season it ('salt to taste') in a step or tip." Change the 0_errors.md checklist line with it (errors.py md). |
| 5 | MINOR | E115, E61 | HANDOVER.md 2a question 7 | Open question for Albert | The question lists the accepted looks, but not all the reviewed points behind them. (a) The cacio e pepe and carbonara strands show no creamy or silky coat (round 2 #1 and #10; it is clear at 2x, and also visible at full slide size), while the taglines say "creamy pecorino" and "Silky egg and pecorino". These are the two weakest accepted photos. (b) The cover (s51) has black flecks on a marinara that has no pepper (round 1 #5). (c) Round 1 #8 was the arrabbiata's chilli flakes drawn as sharp red cubes, not its tomato; the aglio's chilli renders the same way. | Add (a)-(c) to question 7 so Albert answers with the full picture, and record his answer as a D-row. |
| 6 | MINOR | E113 | dishes/spaghetti.md; assets/spaghetti/SOURCES.md; HANDOVER.md | Docs | (a) Flavour table row 08 still says "toasted pine nuts and a basil leaf". The card keeps "4 small basil sprigs" and the photo shows a sprig (left over from round 2 #13). (b) SOURCES.md describes the look that was asked for, not the pick: 02 "smooth slow-cooked ragù coating the strands" (the pick shows glossy beads, round 2 #2) and 09 "crisp golden garlic chips" (lacy discs, round 2 #9). The cacio note leaves out the rice-like pecorino. (c) The HANDOVER status row reads "r1 24->... 34 -> 15 findings", which is garbled (round 1 had 34 findings, round 2 had 15). | Row 08: "toasted pine nuts and a small basil sprig". SOURCES notes: say what each pick shows ("accepted at phone size; beads / lacy discs / rice-like pecorino at 2x"). Status row: "r1 34 -> r2 15 -> r3 6 findings". |

## Follow-up of round 2 (reviews/spaghetti_2026-12-07_r2.md)
(git was not run, as briefed. Evidence comes from the current content file, the slides and the docs, set against round 2's text.)

| r2 # | r2 severity | Status | Evidence |
|---|---|---|---|
| r2 #1 | MINOR | ACCEPTED (photo); FIXED (alt text, note) | Alt text: "Spaghetti cacio e pepe flecked with black pepper, topped with grated pecorino. Recipe card." (91), which is true to the photo at 2x. HANDOVER 2a question 7 asks Albert (pepper dots, rice-like pecorino, 4 attempts). The SOURCES.md note now says "still round at 2x ... reads right at phone size" but leaves out the pecorino (this round #6). The photo is unchanged (md5 matches the 23:49 file). Missing from question 7: no creamy coat (this round #5). |
| r2 #2 | MINOR | ACCEPTED | Listed in question 7 ("bolognese mince as glossy beads"). 5.5a now says "ragù 'smooth, slow-cooked, meat broken down' - glossy beads again (v6)". |
| r2 #3 | MINOR | PARTLY | Both cards now season the sauce. Card 02 step 3: "Add the tomatoes and a pinch of the salt; simmer 45 minutes." Card 03 step 2: "...and a pinch of the salt; simmer 15 minutes, until thick." But a pinch with no taste cue still leaves the sauce flat (this round #1). E151 is filed and is in 4_method 4.3. |
| r2 #4 | MINOR | FIXED | Card 07 step 4: "Off the heat, wait 1 minute; add most of the pecorino in handfuls, tossing with pasta water until creamy." Tip 1 agrees, and the pasta water adds up (120 ml in step 3, the rest in step 4). |
| r2 #5 | MINOR | FIXED | Card 09 step 3: "add most of the chilli". Step 5: "top each with the crisp garlic and the rest of the chilli". The photo shows chilli on top. |
| r2 #6 | MINOR | FIXED | Card 09 step 4: "Toss the spaghetti in the pan over a medium heat for 1–2 minutes...". The rescue cue is still missing (this round #2). |
| r2 #7 | MINOR | FIXED | Card 10 step 1: "in 2 batches, half the butter each, 5 minutes a batch, until golden; keep a quarter back". Step 2: "Return the rest; add the garlic and thyme leaves for 1 minute, then the cream; simmer 3 minutes." E153 is filed. |
| r2 #8 | MINOR | FIXED | List line "Beef mince (ground beef) 500 g 1 lb 2 oz" fits on one line. Steps and tips say "the mince". |
| r2 #9 | MINOR | ACCEPTED | Question 7 has "aglio garlic as lacy discs", and 5.5a lists the garlic chips under "avoid". The SOURCES.md note is not updated (this round #6). |
| r2 #10 | MINOR | ACCEPTED | Question 7 has "carbonara guanciale pile". It does not mention the missing silky coat (this round #5). |
| r2 #11 | MINOR | ACCEPTED | Question 7 has "puttanesca capers like peas" and "tomato as cubes". 5.5a has "capers - green peas". |
| r2 #12 | MINOR | FIXED | The cover badge reads "20–30 MIN / Bolognese 1¼ h" (checked at 2x). Cover alt text: "Cover: 10 Spaghetti Sauces, easy, 20–30 min (bolognese 1¼ h). ..." (92). By my timing, the quickest cards take about 20-25 minutes and marinara and mushroom about 25-30. |
| r2 #13 | MINOR | PARTLY | Fixed: "litres" everywhere (no "4 l" / "3 l" left), flavour row 05 "ground pepper", row 07 "grated pecorino", and the cacio note in SOURCES.md. Still open: row 08 "a basil leaf" (this round #6). |
| r2 #14 | MINOR | FIXED | 5.5a now has the pine nuts under "renders well" (v5 s2 wording), and the garlic chips (v5), ragù beads (v6), cacio pepper dots (v6) and capers under "avoid". |
| r2 #15 | MINOR | FIXED | The HANDOVER status row now reads "Review r2 PASS ... confirmation round 3", though its count is garbled (this round #6). 2a question 7 asks about the cover (s51 provisional; s7 / s23 / s88) and the 2x looks, "Asked 8 Dec 2026". |

Also checked: precheck now fails on unaccepted render warnings (E154).
- tools/precheck.py runs the render lines through `unaccepted(...)` and adds them to the fails.
- test_render_warning_fails_unless_accepted exists and passes.
- The current post has 0 render warnings, and the method boxes on 03 and 08 (the two that were shrunk) are the same
  text size as the other cards.
- E151-E153 are in 4_method 4.3 and in 0_errors.md.

## What I checked and found correct
- **A. Slide text vs content file:** I read all 12 slides line by line against content/spaghetti.json: 72 ingredient
  lines (UK and US), 50 steps and 30 tips. Every changed line appears word for word:
  - 02: list line and steps 3 and 5.
  - 03: step 2.
  - 07: steps 1, 3 and 4.
  - 09: steps 3-5.
  - 10: steps 1-2.
  - Cover: the badge.

  I zoomed in on the method columns of 03, 04, 08, 10 and 11 and on the cover badges. Nothing is cut off, overlapping
  or shrunk, and the ½ and – characters render. Card numbers, titles, taglines and photos belong together. The cover
  has 10, SPAGHETTI, Sauces, Recipe Cards, the subtitle, the badges, the swipe cue and the handle. The closing slide has
  all ten names in order and no clipped tile.
- **B. Completeness:**
  - Every list line is used, and everything used is listed (validate.py agrees). Each card has 5 steps and 3 tips and
    divides into 4 bowls.
  - Kept-back parts add up: olives and capers, guanciale, mushrooms, garlic, chilli ("most" / "the rest"), pecorino
    ("most" / "the rest"; tip 2 "keep a little for the top") and basil.
  - The pasta water adds up on 07 and 09.
  - Every heating step has a heat level or a cue and a time (the 45-minute simmer: #1).
  - Each photo's garnish matches its line: 4 chilli rings, 3 olives, 2 thyme sprigs, basil sprigs, flat shavings,
    parsley, crisp garlic with chilli, a pecorino mound.
- **C. Quantities and conversions:** All 72 US amounts equal what us_measures computes today (run with `show` in the
  scratch copy). My own arithmetic agrees:
  - In the lists: 500 g mince = 1 lb 2 oz (17.6 oz), 120 g milk = ½ cup (−2%), 800 g tomatoes = 3⅓ cups, 80 g oil =
    ¼ cup + 2 tbsp (5.9 tbsp), 4 g pepper = 1¾ tsp, 120 g pecorino = 1¼ cups (+4%), 400 g mushrooms = 5¾ cups, 2 g
    thyme = 2½ tsp, 180 g cream = ¾ cup, 30 g butter = 2 tbsp (−5%), 1 g chilli = ½ tsp (−10%, accepted in round 1).
  - In the steps: 20 g pine nuts = 2½ tbsp, 120 ml = ½ cup, 250 ml = 1 cup, 4 litres = 4 qt, 3 litres = 3 qt.
  - Ratios are unchanged from round 2 (100 g pasta a person; salt 18 g, or 10 g on 05 and 07).
- **D. Food safety:** pasteurised eggs, added off the heat; mince browned "with no pink left" and then simmered; every
  water-into-hot-oil step is off the heat with "(it spits)"; garlic oil and pesto served at once. No alcohol, gelatin,
  enzyme fruit or raw egg. Nothing in round 3 changes any of this.
- **E. Consistency and house rules:**
  - UK spelling throughout; ten different sauces and taglines; ingredient names the same on every card; lists in the
    order of use; the pasta step word for word on every card.
  - Every photo is in house style (ivory gold-rimmed bowl, cream background, same angle and light, no spoon, hand or
    text). The cover is the whole dish with no fork and no bite.
  - Speck scan (run in the scratch copy): the same 8 candidates as round 2. They are shadow gaps between strands, plus
    the 2-3 px fleck on 06 at (923,456), visible only at 6x.
- **F. Caption pack:**
  - The hook names the dish (76 characters), and the flavour list matches the slides.
  - The tips agree with the cards. Tip 2's off-the-heat list holds for 05-08 and 10, including cacio's new step 4.
  - The allergens are exact against every list line: milk on 02 and 05-08 and 10, pine nuts 08, eggs 05, gluten on all,
    fish 04, rennet on 02, 05-08 and 10.
  - 5 lower-case hashtags.
  - 12 alt texts of 79-98 characters, each true to its photo; the cover and cacio lines are updated.
  - POSTING.md keeps the AI label step.
