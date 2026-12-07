# Independent review: pannacotta (2026-12-07, round 2)
Verdict: FAIL
Checked: 12 slides, 10 cards, 97 ingredient lines, 20 US conversions spot-checked
Findings: 0 BLOCKER, 1 MAJOR, 14 MINOR. Round 1 follow-up: 18 FIXED, 6 PARTLY, 0 NOT FIXED.

Precheck: `slides/pannacotta/precheck.json` says PASS (0 fails, 1 warning: card 02 gelatin 0.91%, covered by its set_note).
Its `content_sha256` (3f1af1b5...0f90296) equals `sha256sum content/pannacotta.json`. Slides were rendered at 03:02:55-58,
after the last content edit (03:02:48). `tools/validate.py` (run read-only) gives 0 FAIL, 1 WARN (the same one).

| # | Severity | Slide / card | Field | Problem | Suggested fix |
|---|---|---|---|---|---|
| 1 | MAJOR | slide 03 / card 02 Dark Chocolate | Photo vs garnish line and tip 2 | The plaque is gone, but the garnish is still about 8 long, thin ribbons twisted into tall loops (acetate or tempered ribbons). Tip 2 says "For curls, run a peeler along a room-temperature bar"; a peeler gives short, loosely curled shavings, not loops like these, so a home cook cannot copy the photo (5.1 "a garnish a home cook can copy"; the 5.5 lesson). The line says "shavings" and the tip says "curls". | Regenerate with the 5.5 wording: "a few small, thin, loosely curled chocolate shavings, as made with a vegetable peeler, and a pinch of sea salt flakes". Check the result at 2x zoom. Use one word for them in both the line and the tip. |
| 2 | MINOR | slide 03 / card 02 | Tip 3 | "Serve the sauce just warm, not hot, so the dome keeps its shape." Step 4 now gives a mould size and no shape word, and the photos show a flat-topped pudding shape. This is the last "dome" on any slide (left over from round-1 finding 21). | "Serve the sauce just warm, not hot, so it keeps its shape." |
| 3 | MINOR | slide 03 / card 02 | Method step 5 | "...pour over the chocolate and stir until glossy." Step 3 now says "chopped" for the base chocolate, but the sauce's 60 g piece is never chopped, and whole squares melt unevenly in 100 g of cream (left over from round-1 finding 17). | "For the sauce, heat the cream until steaming, pour over the chopped chocolate; stir until glossy." (about 97 characters) |
| 4 | MINOR | slide 02 / card 01; slide 06 / card 05 | Method step 5 | "slowly whisk in the warm cream" (01) and "slowly whisk in the warm coconut milk" (05): no step warms them. Rule 4.1 says every warm ingredient needs a heating cue, and cards 02 and 03 now have one ("until steaming"). Cold liquid makes the caramel seize and spit more. | Use the cue itself: 01 "For the sauce, cook the sugar to amber; slowly whisk in the steaming cream, butter and half the salt." 05 "For the sauce, cook the sugar to amber, slowly whisk in the steaming coconut milk; simmer 1 minute." |
| 5 | MINOR | slides 02, 05, 06, 10 / cards 01, 04, 05, 09; slides 03, 11 / cards 02, 10 | Sauce serving temperature (steps / tips) | Cards 01, 04 and 05 (caramels) and 09 make a hot sauce in step 5 and never say to cool it before it goes round a turned-out panna cotta. Card 02's own tip says a hot sauce melts it. Card 02 ("just warm") and card 10 ("Serve the compote cool") give no time. Rule 4.1: every cooling has a time. Cards 03, 07 and 08 do give one. | Add a cooling time where it fits, otherwise in a tip: e.g. "cool 15 minutes before serving" for 01, 04, 05, 09; card 02 "cool 10 minutes, until just warm"; card 10 "cool the compote 20 minutes". |
| 6 | MINOR | slide 05 / card 04 Espresso | Photo: garnish | The count now matches (4 on the photo, 4 in tip 3). But the "chocolate-coated coffee beans" are large, perfectly round glossy balls, each about a third of the width of the top, so they read as chocolate truffles or malt balls, not beans (rule 5.3: exactly the garnish line). | Regenerate as "four small, oval, glossy chocolate-coated coffee beans", or accept. |
| 7 | MINOR | slide 05 / card 04; slide 08 / card 07 | Sauce & garnish list amounts | "to finish" is used for garnishes that have a fixed amount: 24 chocolate-coated coffee beans (4 each, tip 3) and 20 g of white chocolate (tip 3). Rule 3.1 keeps "to finish" for garnish to taste and puts counts in the list (its own example is "18 coffee beans"). A shopper reading only the list does not know to buy 24 beans or 20 g. | Card 04: show "24" as the amount (a count spans both columns; the cocoa stays in tip 3's "light dusting"). Card 07: "White chocolate" 20 g / ¾ oz on line 4, with the matcha dust moved to tip 3. Or accept, because the tips give the amounts. |
| 8 | MINOR | slides 03, 05, 08 / cards 02, 04, 07 | Ingredient names (E15, rule 2.4) | The same ingredient has different names. "White choc" (07) vs "White chocolate, chopped" (09). "Choc coffee beans" (list) vs "chocolate-coated coffee beans" (tip 3). "Chocolate shavings" (list) vs "curls" (tip 2). "salt" (02) vs "Flaky sea salt" (01), and card 02's own tagline says "sea salt". | Within 24 characters: card 02 "Choc shavings, sea salt" (23); tip 2 "For shavings, run a peeler..."; card 04 tip 3 "Top each with 4 choc coffee beans..." (or spell "chocolate" out in both places where it fits); card 07 per finding 7. |
| 9 | MINOR | slide 06 / card 05 Coconut & Lime | Photo: garnish | Partly fixed: the rings are gone and there are now three flat, curved chips. They still have a squiggly, brain-like surface and near-black, saw-toothed edges, which contradicts tip 2 ("until golden") and the 5.5 lesson ("golden-brown at the edges"). The zest is long, pale, bright-green curls that look like spring-onion curls, not lime zest. | Regenerate: "three thin, flat toasted coconut chips, golden with light-brown edges, smooth surface; a few fine dark-green lime zest threads". Or accept with Albert. |
| 10 | MINOR | slide 08 / card 07 Matcha | Photo: garnish | The shard is now thin and irregular, but at 2x zoom it still has engraved squiggles (a circle and strokes) that read as handwriting or glyphs (rule 5.6: no text). The matcha "dust" is a coarse, crumb-like crust, not a sifted dusting, and green dots cover the sides down to the base. | Regenerate: "one plain, smooth, thin snapped shard of white chocolate" and "a fine, even, sifted dusting of matcha on the top only". |
| 11 | MINOR | slides 09, 11 / cards 08, 10 (and slide 04 / card 03) | Photos: specks | The raspberry and blueberry domes still show about 5-8 dark, vanilla-like specks each on the sides. The pistachio dome has 2-3 faint ones. None of these bases has vanilla, and both fruit bases are sieved (rules 5.3 / 5.6: no specks unless vanilla). Left over from round-1 finding 20. | Regenerate with "a perfectly smooth, even, uniform colour" (5.5 lesson) or retouch the specks. |
| 12 | MINOR | slide 11 / card 10 Wild Blueberry | Photo vs title and lines; tip 3 | The berries on top and in the compote are large cultivated blueberries (each about a quarter to a third of the width of the top), with a marbled, painted look. Wild blueberries are small (about 5-8 mm). Tip 3's "a few fresh berries" is also hard to follow: fresh wild blueberries are rarely sold outside a short season, and tip 1 already says frozen are fine. | Regenerate with "small, pea-sized wild blueberries with a matte bloom". Tip 3: "Serve the compote cool, with a few berries on top." |
| 13 | MINOR | slide 10 / card 09 Passion Fruit | Tip 1 | "you need about 5 for the sauce" for 120 g of pulp. A ripe passion fruit gives about 15-20 g of pulp with seeds (nigella.com: 10 fruit is about 150 g; other kitchen guides say 15-20 g), and the wrinkled fruit the tip recommends give less. Five fruit give about 75-100 g, up to a third short. | "Wrinkled passion fruit are the ripest; you need 6 to 8 for the sauce." |
| 14 | MINOR | slide 08 / card 07 | Tip 3 | "Melt 20 g (¾ oz) white chocolate thinly on baking paper, then snap into shards." It gives no gentle-melt cue (white chocolate scorches easily) and no setting time; untempered white chocolate stays bendy at room temperature. Rule 4.1: every wait has a time. | "Spread 20 g (¾ oz) gently melted white chocolate thin on baking paper; chill 10 minutes, snap." (about 90 characters, over 4.4's 80; check it fits on one line, or drop "gently") |
| 15 | MINOR | dishes/pannacotta.md (not on slides) | Dish brief vs card | The brief's flavour table still says "3 chocolate-coated coffee beans each" for card 04 (the card says 4) and "six 120 ml dome moulds"; 3_quantities 3.3 and 5_imagery 5.1 still say "dome", while step 4 now avoids the word and the photos show a flat-topped pudding shape. | Update the brief to 4 beans. Ask Albert whether the rules should say "dome" or "pudding shape (flat top)", since D5 says dome and D8 chose this photo. |

## What I checked and found correct
- **A. Slide text vs content file:** I opened all 12 slides and compared every line with `content/pannacotta.json`: 97 ingredient lines (UK and US), 50 steps and 30 tips are present, identical to the file, unclipped and not overlapping. Every card number, title, tagline and photo belong together (slide 02 = card 01 vanilla ... slide 11 = card 10 blueberry). Cover: "10", PANNA COTTA / Variations, RECIPE CARDS pill, subtitle "From classic vanilla to matcha and mango." (both are cards), badges EASY / Home recipes, 25 MIN / + 6 h to set (= "Chill for 6 hours"), 10 RECIPES / Full recipe cards, swipe cue with arrow, @easy_recipes_simple. Closing: all 10 flavours in order 01-10, names equal to each card's `short`, the save / share / follow lines and the handle. At 2x zoom no thumbnail touches or clips its tile edge.
- **B. Recipe completeness:** every base and sauce item is used in its method or is a garnish; every ingredient the method names is listed. Cards 01, 03, 04, 05, 06, 08, 09 and 10 have the listed garnish in the photo and nothing extra; 02, 04, 05 and 07 are noted above. Sauce colours match the sauces (amber caramel, dark ganache, pistachio, near-black espresso caramel, pale-gold coconut caramel, orange mango, deep-green matcha, ruby raspberry, golden passion fruit with seeds, violet compote). Vanilla seed specks appear only on the vanilla card and cover. Every card has exactly 5 steps in working order and 3 tips. Every base heating step reads 80–85 °C (176–185 °F), "Do not boil." on all 10. Bloom is 10 minutes and chill 6 hours or overnight. Cues are given: to amber, until steaming, until the sugar dissolves, simmer 1 / 3 / 5 minutes, until some burst; cool 5 / 15 minutes on 03, 06, 07, 08, 10. "Serves 6" = "6 lightly oiled 120 ml (½ cup) moulds" on all 10. Card 01's shard is now made before the cream goes in, and the salt is split half in the sauce, half on top. No tip is repeated across cards, and the general gelatin-sheet and turn-out tips appear once, on card 01.
- **C. Quantities and conversions:** I recomputed every card by hand (and validate.py agrees):
  - Base totals 724-780 g, so portions are 121-130 g, inside 3.3's 110-130 g. Cards 06, 08 and 10 (about 124 ml of mix each) fill a ½-cup mould to the brim; I noted this but did not make it a finding.
  - Gelatin: 1.18-1.30% for plain cards, 1.28-1.30% for fruit cards, 0.91% for card 02 and 1.07% for card 09 (both with set_notes). Bloom water is 5 x the gelatin on all 10.
  - Sugar is 7.8-10.2%. Card 02 is 6.5% and card 09 is 5.3%, with chocolate supplying the rest.
  - Sauces are 134-190 g for 6. Card 01 is 212 g, above 3.3's 180 g guide but equal to the rules' own example in 2.7, so I did not flag it.
  - US spot-checks by my own arithmetic against `tools/us_measures.py`, all within 8%:
    - cream 400 g / 238 x 48 = 80.7 tsp -> 1⅔ cups (0.8%)
    - milk 180 g -> 35.4 tsp -> ¾ cup (1.7%)
    - sugar 75 g -> 18.0 tsp -> ¼ cup + 2 tbsp (0%)
    - sugar 60 g -> 14.4 tsp -> ¼ cup + 2½ tsp (0.7%)
    - gelatin 10 g / 2.9 = 3.45 tsp -> 1 tbsp + ½ tsp (1.5%)
    - gelatin 8 g -> 2.76 tsp -> 2¾ tsp (0.3%)
    - coconut milk 100 g / 241 x 48 = 19.9 tsp -> ⅓ cup + 1 tbsp (4.6%); I confirmed King Arthur's chart lists canned coconut milk at 241 g a cup
    - coconut chips 10 g / 60 x 48 = 8 tsp -> 2 tbsp + 2 tsp (0%; King Arthur large flakes 60 g a cup)
    - pistachio paste 40 g / 312 x 48 = 6.15 tsp -> 2 tbsp (2.5%)
    - pistachios 30 g / 120 x 48 = 12 tsp -> ¼ cup (0%)
    - mango purée 150 g / 250 x 48 = 28.8 tsp -> ½ cup + 2 tbsp (4.2%)
    - raspberries 150 g / 120 = 1.25 cups -> 1¼ cups
    - wild blueberries 150 g / 155 = 0.97 cup -> 1 cup (3.3%)
    - matcha 8 g / 2.0 = 4 tsp -> 1 tbsp + 1 tsp
    - water 40 g -> 8.1 tsp -> 2 tbsp + 2 tsp (1.3%)
    - dark chocolate 60 g / 28.35 = 2.12 oz -> 2 oz (5.5%)
    - lime juice 10 g / 224 x 48 = 2.14 tsp -> 2 tsp (6.7%, the largest)
    - butter 20 g / 227 x 48 = 4.23 tsp -> 1½ tbsp (6.4%)
    - espresso in tip 120 g -> 24.3 tsp -> ½ cup (1.3%)
    - white chocolate in tip 20 g -> 0.71 oz -> ¾ oz (6.3%)
  - `us_measures.py show` reproduces every stored US value, with no mismatches. Every gram figure in a step or tip carries its US measure: "9 g = 1 tbsp", "120 g (½ cup)", "20 g (¾ oz)", "120 ml (½ cup)".
- **D. Food safety:**
  - Mango is tinned in the base and the sauce, and the card says so (tip 1: raw mango stops the set; simmer fresh purée). The fresh mango cubes are diced just before serving (tip 3). There is no other enzyme fruit.
  - Gelatin always goes in off the heat, and no base is boiled.
  - The acidic purées (mango, raspberry, blueberry) go in after 5 minutes' cooling. Passion fruit is in the sauce only.
  - Every caramel (01, 04, 05) says "slowly whisk in", and card 04 also has the spitting tip.
  - The hot-water dip for turning out is 3 seconds. There is no raw egg and no alcohol.
  - The caption still needs the allergens (milk, pistachio, soy lecithin in chocolate), "gelatin, not vegetarian" and the AI label; the caption is not among this review's inputs.
- **E. Consistency and house rules:**
  - "Heavy cream (35%)", "Pistachio paste (100%)", "Coconut milk (full-fat)", "Dark chocolate (70%)", "Wild blueberries" and "Gelatin (200 bloom)" are now named the same on every line. The exceptions are in finding 8.
  - Spelling is UK throughout (flavour, colouring, moulds, tinned, purée; no color / flavor / mold / canned).
  - All 10 flavours, short names and taglines are different, and each card has its own garnish.
  - °C always comes with °F. Theme A fonts and the "Quick Tips" panel are on every card.
  - Every photo has the seamless cream background, the same high three-quarter angle and light, the ivory coupe plate with a thin gold rim and a glossy, even sauce pool.
  - There are no spoons, hands, cameras or props, and no text apart from the shard marks in finding 10.
  - The cover is the whole vanilla dessert, untouched, with no spoon and no bite.

## Round 1 follow-up (reviews/pannacotta_2026-12-07.md)
| R1 # | Round-1 problem (short) | Status | Evidence now |
|---|---|---|---|
| 1 | Card 04: cocoa on photo and in tip, in no line | FIXED | Slide 05 line 4 "Choc coffee beans, cocoa / to finish"; tip 3 "a light dusting of cocoa"; photo shows a light dusting. |
| 2 | Card 04: 5 beans on photo vs 3 in tip vs 18 in list; beans look plain roasted | FIXED | Photo shows 4, tip 3 says 4 and the list no longer gives a conflicting count. The beans are now smooth and chocolate-coated (but read as truffles: new finding 6). |
| 3 | Card 07: matcha dusting in no line | FIXED | Slide 08 line 4 "White choc, matcha dust / to finish". The dust's texture is in new finding 10. |
| 4 | Card 02: chocolate plaque; tempered tubes, not peeler curls | PARTLY | The plaque is gone and the line now says "Chocolate shavings, salt", but the garnish is long looped ribbons, still not peeler shavings (finding 1, MAJOR). |
| 5 | Card 05: artefact rings, brain-like texture; zest like chives | PARTLY | The rings are gone: three flat, curved chips. The brain-like texture and near-black edges remain ("until golden" in tip 2), and the zest reads as spring-onion curls (finding 9). |
| 6 | Card 01: shard tip in wrong order; shard and top salt in no line | FIXED | Tip 2 "Before adding the cream, spoon a little caramel onto baking paper; snap once set."; step 5 "half the salt"; tip 1 "top with a shard and the remaining salt". |
| 7 | Cards 01, 05: no caramel spitting warning | FIXED | Step 5 on both cards now says "slowly whisk in". |
| 8 | Card 06: purée into hot base without cooling | FIXED | Step 3 "stir in the gelatin; cool 5 minutes, then whisk in the mango purée. Strain." |
| 9 | Card 10: tip about lemon keeping the base lilac was untrue | FIXED | Tip 2 "Sieve the purée well so the lilac cream stays perfectly smooth." |
| 10 | Card 01: vanilla seeds not used | FIXED | Step 2 "...sugar, vanilla pod and scraped seeds to 80–85 °C (176–185 °F)". |
| 11 | Card 01: sheet users not told to skip the water | FIXED | Tip 3 "Gelatin: 9 g = 1 tbsp powder or 4½ gold sheets (soak, squeeze, skip the water)." |
| 12 | Cards 05, 07: missing "Do not boil."; matcha tip vs 85 °C | FIXED | Both step 2s end "Do not boil."; card 07 tip 2 "Don't heat matcha above 85 °C (185 °F)". |
| 13 | Cards 02, 03: warm ingredients with no heating cue | FIXED | 02 "heat the cream until steaming"; 03 "warm the milk until steaming". The same gap remains on cards 01 and 05 ("warm cream", "warm coconut milk"): new finding 4. |
| 14 | Cards 03, 07, 08: cooling with no time | FIXED | 03 "cool 15 minutes"; 07 "cool 5 minutes"; 08 "sieve and cool 15 minutes". Untimed or missing cooling on 01, 02, 04, 05, 09, 10 is new finding 5. |
| 15 | Portions 132-138 g overfill 120 ml moulds; validate range too loose | FIXED | Bases are now 724-780 g, so portions are 121-130 g; validate.py's portion range is 110-130 g. |
| 16 | Same ingredient, different names (cream, paste, coconut milk, blueberries) | FIXED | Every cream line reads "Heavy cream (35%)"; "Pistachio paste (100%)" and "Coconut milk (full-fat)" on both lines; "Wild blueberries" / "Wild blueberry purée". New naming gaps are in finding 8. |
| 17 | Chocolate not marked chopped (cards 02, 09) | PARTLY | 02 step 3 "add the chopped chocolate"; 09 "White chocolate, chopped". Card 02's sauce chocolate is still not chopped (finding 3). |
| 18 | Card 04: two shots, but the card needs 120 g | FIXED | Tip 1 "Brew 120 g (½ cup), about four shots: half for the base, half for the sauce." |
| 19 | Card 09: no garnish line; 1.07% gelatin without a set_note | FIXED | Tip 3 "Save 2 tbsp of the sauce to spoon on top just before serving."; set_note "white chocolate firms the set a little (1.0-1.1%)". |
| 20 | Specks on pistachio, espresso, raspberry, blueberry domes | PARTLY | Espresso specks now read as fallen cocoa (acceptable). Pistachio has 2-3 faint specks; raspberry and blueberry still show about 5-8 each (finding 11). |
| 21 | Photos show a flat-topped pudding shape, steps say "dome moulds" | PARTLY | All 10 step 4s now read "Pour into 6 lightly oiled 120 ml (½ cup) moulds", which resolves it for the method: a cook buys a mould by size and the photo shape is a common one. But card 02 tip 3 still says "so the dome keeps its shape" (finding 2), and the brief and rules still say "dome" (finding 15). |
| 22 | Card 07: thick embossed white chocolate block | PARTLY | It is now a thinner, irregular shard, but engraved glyph-like marks remain (finding 10). |
| 23 | Card 03: heap of pistachios vs 15 g | FIXED | The line is now 30 g (5 g a serving). The photo has about 30 small pieces, which is consistent with 5 g. Tip 3 says "a spoonful". |
| 24 | Closing thumbnails 05, 08 clipped at the top | FIXED | At 2x zoom every garnish sits clear of its tile's top edge. |
