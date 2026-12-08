# Independent review: spaghetti (2026-12-08, round 4 - confirmation)
Verdict: PASS
Checked: 12 slides, 10 cards, 72 ingredient lines, 72 US amounts against tools/us_measures.py `show` (all stored = computed) and 12 by my own arithmetic (including the 4 amounts in steps)
Findings: 0 BLOCKER, 0 MAJOR, 5 MINOR

Standout:
- **All four card changes are in and read correctly on the slides.** At 2x, nothing is cut off, overlapping or shrunk.
  - 02 step 3: "...simmer gently 45 minutes; salt to taste."
  - 03 step 2: "...simmer 15 minutes, until thick; salt to taste."
  - 07 step 3: "Tip the spaghetti into the pan with 120 ml (½ cup)..."
  - 09 steps 2 and 4 match the change list word for word.
- **The gate is clean.**
  - precheck.json says PASS, with 0 fails and 0 warnings.
  - Its content_sha256 (746088c0...be3056) equals sha256(content/spaghetti.json). Its caption_sha256 (5d667c3c...6a7674) equals sha256(content/spaghetti_caption.json).
  - I ran the checks in a scratch copy (/tmp; no file in the repo changed):
    - pytest: 106 passed (the new E156 test is included).
    - validate: 0 FAIL, 0 WARN.
    - caption check: 0 FAIL, 0 WARN.
    - errors.py check: 129 errors, 177 findings classified.
    - precheck: PASS.
  - The re-rendered slides, caption.txt, alt_text.txt, POSTING.md, contact sheet and speck sheet are byte-identical to
    the ones in slides/spaghetti/.
- **Most worth a fix (#1, #2): salting is now uneven across the three plain sauces.**
  - Cards 02 and 03 say "salt to taste".
  - Card 01 (840 g of marinara) still only offers "a pinch of the salt". The rule now says "never only 'a pinch'".
  - The narrowed E151 rule still fails card 09: aglio e olio gets its salt only from the pasta water, and the rule does
    not exempt that.
- **Two small wording points.**
  - Pesto step 5 tosses the spaghetti without naming a pan (#3, E155).
  - Aglio step 4's new "until it clings" lost the visible end cue (#4).
- **Every fix I suggest was tried in the scratch copy: precheck PASS, 0 warnings, no shrunk box.** I also tried round 3's
  "until the sauce clings" wording for aglio: it shrinks the method box, so precheck FAILs (E154). Do not use it.
- **Accepted photo looks and the provisional cover s51 (HANDOVER 2a question 7): still a fair call.**
  - No photo has changed since round 3 (every asset is dated 23:49 on 7 Dec or earlier).
  - Each one reads as the right dish at phone size and on the closing grid.
  - Question 7 now lists every reviewed point: the creamy-coat gap on cacio and carbonara, the cover flecks and the
    chilli cubes. It is the owner's call, not a reviewer's.

| # | Severity | Error id | Slide / card | Field | Problem | Suggested fix |
|---|---|---|---|---|---|---|
| 1 | MINOR | E151 | slide 02 / card 01 Marinara | Tip 2 | "Taste at the end; add a pinch of the salt to the sauce if it needs it." This is now the only tomato sauce that offers just "a pinch". The sauce is about 840 g (800 g tinned tomatoes and 40 g oil) and has no cheese, cured meat or anchovy, so the narrowed E151 applies. Its new clause says "never only 'a pinch' for a large pot of sauce". Round 3 #1's arithmetic holds here too: a pinch is about 0.4 g, a fraction of what this much sauce needs. Cards 02 and 03 now say "salt to taste", so the three sauces read differently. | Tip 2: "Salt the sauce to taste at the end: tinned tomatoes vary in salt." (65 characters). In the scratch copy it fits on one line and precheck PASSes. |
| 2 | MINOR | E151, E143 | slide 10 / card 09 Aglio e Olio; skill/references/4_method.md 4.3 | Rule vs card | Round 3 #4 asked for E151 to be narrowed so that cards salted from elsewhere pass. The exemption names only cheese, cured meat and anchovy. Card 09's sauce is oil, garlic, chilli and pasta water: none of those, and the card never mentions salt. As written, the rule still fails card 09. The next reviewer will flag it, or the next writer will salt one oil sauce and not the other. Round 3 cleared 09 only on "the pasta water". Separately, 4_method.md 4.3 leaves out the clause "never only 'a pinch' for a large pot of sauce", which errors.yaml and 0_errors.md have. That clause is the one card 01 trips (#1). | Preferred: card 09 tip 2: "Toss hard, then salt to taste: the oil and starchy water turn into the sauce." (77 characters; scratch precheck PASS). Nothing in this sauce is salty. Or add "or only salted pasta water (aglio e olio)" to the rule's exemption. Either way, copy the pinch clause into 4_method.md 4.3 (errors.py md and check). |
| 3 | MINOR | E155 | slide 09 / card 08 Basil Pesto | Step 5 | "Off the heat, toss the spaghetti with the pesto and some pasta water; ..." names no container. The pesto is in the blender, and the only pans used are the pasta pot and step 1's pine-nut pan, so "off the heat" points at neither clearly. Since cacio was fixed, this is the last step that moves food without saying where (E155). | "Off the heat, toss the spaghetti and pesto in the pot with pasta water; top 4 bowls with pine nuts and basil." (109 characters; the content check aims for 110 or fewer). Scratch: validate 0 WARN, precheck PASS. A longer "in its pot ... and some pasta water" version is 113 characters and FAILs precheck. |
| 4 | MINOR | NEW | slide 10 / card 09 Aglio e Olio | Step 4 | The change added the rescue cue ("adding pasta water"). To make room, it cut the end cue to "until it clings". It is unclear what "it" refers to (the spaghetti? the pan?). The visible sign that the oil and water have come together ("cloudy", round 2 and round 3's wording) is gone. A beginner tosses for 1-2 minutes with no clear picture of done. Round 3's suggested "until the sauce clings" shrinks the method box in the scratch render (precheck FAIL, E154). | "Toss the spaghetti in the pan over a medium heat for 1–2 minutes, adding pasta water, until glossy." (99 characters). Cards 01, 03 and 04 use the same cue. Scratch: precheck PASS, 2 lines, no shrink. |
| 5 | MINOR | E113 | assets/spaghetti/SOURCES.md; HANDOVER.md section 2; skill/SKILL.md | Docs | (a) Round 3 #6(b), half done. The 07 and 09 notes now say what the picks show (q7). The 02_bolognese note still gives what was asked for ("smooth slow-cooked ragù coating the strands, flat shavings"), but the pick shows glossy beads at 2x (q7). (b) The HANDOVER status row "Error catalogue (D16)" still says "116 errors, all 122 review findings classified (panna cotta + mousse rounds 1-4)", and SKILL.md line 25 also says "116 errors". errors.py check now reports 129 errors and 177 findings, spaghetti included. | SOURCES 02 note: "review r1 #1: retake for a smooth ragù; the pick shows glossy beads at 2x, accepted at phone size (q7); flat shavings". Counts: "129 errors, all 177 review findings classified (panna cotta, mousse, spaghetti)", or drop the number from SKILL.md. |

## Follow-up of round 3 (reviews/spaghetti_2026-12-07_r3.md)
(git was not run, as briefed. Evidence comes from the current content file, the rendered slides, the docs and the scratch-copy runs.)

| Round 3 finding | r3 severity | Status | Evidence |
|---|---|---|---|
| r3 #1 | MINOR | FIXED | Card 02 step 3: "Add the milk; simmer until almost gone. Add the tomatoes; simmer gently 45 minutes; salt to taste." Card 03 step 2: "Add the tomatoes, crushed by hand; simmer 15 minutes, until thick; salt to taste." Both are word for word as suggested, and both fit on 2 lines on slides 03 and 04 at 2x. The 45-minute simmer now says "gently". E151's prevent text now reads "salt to taste ... never only 'a pinch'". precheck: 0 render warnings. Card 01 still uses "a pinch" (this round #1). |
| r3 #2 | MINOR | FIXED | Card 09 step 4: "Toss the spaghetti in the pan over a medium heat for 1–2 minutes, adding pasta water, until it clings." The heat and the rescue cue are both there, and the pasta water adds up (120 ml in step 3, the rest in step 4). The shortening lost the end cue (this round #4). |
| r3 #3 | MINOR | FIXED | Card 07 step 3: "Tip the spaghetti into the pan with 120 ml (½ cup) pasta water; toss over a low heat 1 minute." "The pan" is step 1's pepper pan. E155 is in errors.yaml, 4_method.md 4.3 and 0_errors.md. Card 08 step 5 is one more case of it (this round #3). |
| r3 #4 | MINOR | PARTLY | E151 is narrowed in errors.yaml, 0_errors.md and 4_method.md 4.3 ("no salt from cheese, cured meat or anchovy"). That now clears 04-08 and 10, but not 09, whose only salt is the pasta water. 4_method.md also lacks the "never only a pinch" clause (this round #2). |
| r3 #5 | MINOR | FIXED | HANDOVER 2a question 7 now has all three points: (a) "The weakest two: cacio e pepe and carbonara strands show no creamy / silky coat although their taglines promise one"; (b) "The cover (s51) has black flecks on a marinara with no pepper"; (c) "arrabbiata and aglio chilli flakes as sharp red cubes". It is still marked "Asked 8 Dec 2026". |
| r3 #6 | MINOR | PARTLY | (a) Fixed: flavour-table row 08 reads "toasted pine nuts and a small basil sprig". (c) Fixed: the status row reads "r1 34 -> r2 15 -> r3 6 findings". (b) Partly: the SOURCES.md notes for 07 ("no creamy coat at 2x ... q7") and 09 ("lacy discs with brown rims at 2x (accepted at phone size, q7)") are fixed. The 02 note still gives the target, not the pick (this round #5). |

Also checked: the changes that are not in the post.
- **E156, `errors.py ingest`:**
  - It now stops at the first "## " heading after the findings rows and skips repeated row numbers.
  - test_ingest_reads_the_findings_table_only exists and passes.
  - E156 is in errors.yaml, in 0_errors.md (with its tool rule and test) and in 7_review.md (section 7.2a).
  - This report numbers round 3's rows "r3 #n", so ingest will read only rows 1-5 above.
- **Dish brief row 08:** fixed (see r3 #6).
- **HANDOVER:** the status row and question 7 are fixed (see r3 #5 and #6).
- **Accepted polish (question 7):** still a fair call.
  - The photos have not changed since round 3. Every asset is dated 23:49 on 7 Dec or earlier, and round 3 was written at 00:11 on 8 Dec.
  - The speck sheet is byte-identical: the same 8 candidates. They are shadow gaps between strands, plus the 2-3 px
    fleck on 06 at (923,456).
  - At 2x I again saw: the arrabbiata's 4 chilli rings, 2 thyme sprigs and the kept-back mushrooms on card 10, and the
    cover's dark flecks and white glints on the marinara.
  - The flecks could pass as oregano at phone size, but they are listed in question 7 for Albert.
  - Delivery should put question 7 (cover s51 first) to Albert before he posts.

## What I checked and found correct
- **A. Slide text vs content file:**
  - I read all 12 slides line by line against content/spaghetti.json: 72 ingredient lines (UK and US), 50 steps and 30
    tips. All match.
  - I zoomed in on the method columns of 03, 04, 08 and 10 at 2x. Nothing is clipped, overlapping or shrunk, and the ½,
    – and ù characters render.
  - Card numbers, titles, taglines and photos belong together.
  - The cover has 10, SPAGHETTI, Sauces, Recipe Cards, the subtitle, the three badges ("20–30 MIN / Bolognese 1¼ h"),
    the swipe cue and the handle.
  - The closing slide shows all ten in order, with names matching the cards and no clipped tile.
- **B. Completeness:**
  - Every list line is used, and everything used is listed (validate.py agrees). Each card has 5 steps and 3 tips and
    divides into 4 bowls.
  - Kept-back parts add up: olives and capers, guanciale, mushrooms, garlic, chilli, pecorino and basil sprigs.
  - The pasta water adds up on 07 and 09.
  - Every heating step has a heat word or a cue, and a time.
  - Each photo's garnish matches its line.
  - "Salt to taste" in 02 and 03 (before the pasta step's "with the salt") reads as a pinch from the jar. Salt is a
    listed pantry item, so this is no finding.
  - Ingredient names are the same in each card's list and steps ("sliced garlic" = "Garlic cloves, sliced").
- **C. Quantities and conversions:**
  - All 72 US amounts equal what us_measures computes (scratch `show`).
  - My own arithmetic agrees:
    - 40 g oil = 3 tbsp
    - 250 g cream = 1 cup (−4%)
    - 60 g butter = ¼ cup (−5%)
    - 120 g milk = ½ cup
    - 500 g mince = 1 lb 2 oz
    - 400 g spaghetti = 14 oz
    - 30 g pine nuts = 3½ tbsp
    - 18 g fine salt = 1 tbsp
    - 10 g salt = 1¾ tsp
    - 400 g sliced mushrooms = 5¾ cups
  - The amounts in steps check out: 120 ml = ½ cup, 250 ml = 1 cup, 4 / 3 litres = 4 / 3 qt, 20 g toasted pine nuts = 2½ tbsp.
  - The ratios have not changed since round 3.
- **D. Food safety:**
  - Carbonara uses pasteurised eggs, added off the heat.
  - The mince is browned "with no pink left" and then simmered.
  - Water going into hot oil is off the heat, marked "(it spits)".
  - Garlic oil and pesto are served at once.
  - No alcohol, gelatin, enzyme fruit or raw egg.
  - The round 4 wording changes none of this.
- **E. Consistency and house rules:**
  - Spelling is UK throughout; the ten sauces and taglines are all different; ingredient names match from card to card.
  - The pasta step is word for word the same on every card (cacio: 3 litres).
  - Every photo is in house style: ivory bowl with a gold rim, cream background, same angle and light, no spoon, hand or text.
  - The cover is the whole dish, with no fork and no bite.
  - DECISIONS D23-D26 are respected.
- **F. Caption pack:**
  - The hook names the dish (76 characters), and the flavour list matches the slides.
  - Tip 2's off-the-heat list holds for 05-08 and 10. Tip 3 ("Taste before salting the sauce") agrees with the new
    "salt to taste".
  - The allergens are exact against every list line: milk on 02, 05-08 and 10; pine nuts on 08; eggs on 05; gluten on
    all; fish on 04; rennet on 02, 05-08 and 10.
  - 5 lower-case hashtags.
  - 12 alt texts of 79-98 characters, each true to its photo.
  - POSTING.md keeps the AI label step.
