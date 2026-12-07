# Independent review: pannacotta (2026-12-07, round 3)
Verdict: FAIL
Checked: 12 slides, 10 cards, 97 ingredient lines, 26 US conversions spot-checked
Findings: 0 BLOCKER, 1 MAJOR, 11 MINOR. Round 2 follow-up: 10 FIXED, 5 PARTLY, 0 NOT FIXED.

Precheck: `slides/pannacotta/precheck.json` says PASS (0 fails; 1 warning: card 02 gelatin 0.91%, covered by its
set_note). Its `content_sha256` (1d584ece...22f6a8c4) equals `sha256sum content/pannacotta.json`. Order of files:
content 03:24:16, photos 03:27:50, slides 03:27:57-03:28:00, so every slide was rendered from the current content and
photos. `tools/validate.py` (run read-only) gives 0 FAIL, 1 WARN (the same one). `tools/us_measures.py show` reproduces
every stored US value.

The only thing that stops a PASS is finding 1: the chocolate card's photo shows something its own tip cannot make. A
text-only fix is enough. Findings 2 and 3 are one-line method fixes. The rest are photo polish or naming.

| # | Severity | Slide / card | Field | Problem | Suggested fix |
|---|---|---|---|---|---|
| 1 | MAJOR | slide 03 / card 02 Dark Chocolate | Photo vs garnish line and tip 2 | The loops are gone, but the new garnish is four large, flat, angular chocolate shards. They are about 2-3 mm thick, each about a third of the width of the top, have a scratched surface, and stand in a fan. The line says "Choc shavings, sea salt". Tip 2 says "For shavings, run a peeler along a room-temperature bar of chocolate", and that gives small, thin, loose curls. A cook following the card cannot make what the photo shows (rule 4.4: no tip may contradict the photo; brief B6). | Either regenerate with the 5.5 wording ("a few small, thin, loosely curled chocolate shavings, as made with a vegetable peeler, and a pinch of sea salt flakes") and check at 2x, or change the words to match the photo: line "Choc shards, sea salt" (21 characters) and tip 2 "For shards, snap a thin bar of dark chocolate into small triangles." (Don't reuse card 07's spread-and-chill tip.) |
| 2 | MINOR | slide 08 / card 07 Matcha | Method step 5 | "...simmer the sugar and water 1 minute, cool 5 minutes, whisk in the matcha." The 5 minutes come before the matcha goes in, and nothing comes after it. The sauce is still about 70 °C when the card ends, and it goes round a chilled panna cotta. Rule 4.1 says every hot sauce cools for a stated time before it meets the panna cotta. Every other cooked sauce now has a final time (01, 03, 04, 05, 09: 15 minutes; 02: 10; 08: 15; 10: 20). Card 02's own tip says a hot sauce makes the panna cotta lose its shape. | "For the sauce, simmer the sugar and water 1 minute, cool 5 minutes, whisk in the matcha; cool 10 minutes." (about 104 characters) |
| 3 | MINOR | slide 05 / card 04 Espresso | Method step 5 | "...then slowly whisk in the espresso and cream". The 30 g of cream has no warming cue. The sauce's espresso is brewed with the base's (tip 1), so it has cooled by the time the sauce is made, even though the line says "Espresso, hot". Cards 01 and 05 were fixed in round 2 to say "steaming" for the same reason: cold liquid makes caramel seize and spit more (rule 4.1, every warm ingredient has a heating cue). | "For the sauce, cook the sugar to amber; slowly whisk in the espresso and cream, heated until steaming; cool 15 minutes." (about 113 characters, three lines like card 01) |
| 4 | MINOR | slide 06 / card 05 Coconut & Lime | Photo: garnish | Moving from chips to desiccated coconut removed the ring and brain artefacts. At 2x, though, the "toasted desiccated coconut" is a pile of plump, smooth, worm-shaped pellets that read as cooked rice or broken noodles, not fine, dry, golden shreds. The "lime zest" is short, bright-green hollow tubes that read as chopped chives (round 1 #5 and round 2 #9 said the same). On a white dessert, the plate reads as savoury. | Regenerate: "a small, neat sprinkle of fine, dry, golden toasted desiccated coconut shreds and a few very fine, dark-green lime zest threads". Or accept with Albert. |
| 5 | MINOR | slide 08 / card 07 Matcha | Sauce & garnish list vs tip 1 and photo | Matcha dust is on the photo, and tip 1 says "sift a pinch on top to finish", but no line covers it. All 8 g of matcha goes into the base and all 4 g into the sauce. Round 2 marked round-1 #3 FIXED because the line read "White choc, matcha dust". When the white chocolate got its own 20 g line (round-2 #7), the matcha dust dropped out of the list again. | Line 3: "Matcha (culinary grade)" "5 g" (US "2½ tsp"), with tip 1 "...; keep a pinch to sift on top." Or accept, because the cook already has matcha. |
| 6 | MINOR | slide 08 / card 07 Matcha | Photo: garnish | The engraved glyphs are gone (round 2 #10). But the "pinch" of matcha is a coarse, crumb-like crust over the whole top, with green dots down the sides to the base. The white chocolate is a thick, curved piece with rounded edges, like a curl or a coconut chip, while tip 3 (spread thin, chill, snap) gives a flat, thin, angular shard. | Regenerate: "a fine, even, sifted dusting of matcha on the top only; one flat, thin, irregular snapped shard of plain white chocolate". Or accept. |
| 7 | MINOR | slide 05 / card 04 Espresso | Photo: garnish | The count now matches (4 in the photo, 4 in tip 3), and the beans are oval and chocolate-coated. They are still oversized: each is about a third of the width of the top (5.5 lesson: about a fifth; a real chocolate-coated bean is about 1.2 cm), so they read as chocolate mini-eggs or almonds. | Regenerate as "four small, slightly oval chocolate-coated coffee beans, each about one fifth of the width of the top", or accept. |
| 8 | MINOR | slides 04, 09, 11 / cards 03, 08, 10 | Photos: specks | The pistachio, raspberry and blueberry domes each still show 3 tiny dark specks, at the same three places on all three (upper left side, right side, lower left). So they come from the shared clean base. They are fewer and smaller than in round 2, and hard to see at phone size. No vanilla is in these bases (rules 5.3 / 5.6). | Retouch the three specks on the clean base (or on these three images) before the next edit run. Or accept. |
| 9 | MINOR | slide 04 / card 03 Pistachio | Photo: garnish | At 2x the chopped pistachios look like candy or plastic pieces: smooth-faced blocks, each one flat colour (lilac, butter-yellow or bright green). Real chopped pistachios are green kernel pieces with thin purple-brown skin flecks (5.5 lesson: "irregular green and pale-yellow shards with a little skin"). The amount (about 30 pieces, 5 g) is fine. | Regenerate with the 5.5 wording, or accept. |
| 10 | MINOR | slide 02 / card 01 (and cover) | Photo: caramel shard | The shard is opaque and crumbly, not glassy. On card 01 it has pale, oval, seed-like flecks that read as sesame or nut brittle. The recipe's shard is plain caramel (tip 2). A viewer could assume sesame or nuts, both allergens. | The cover is Albert's pick (D8), so accept it and keep the caption's allergen line exact (no sesame or nuts on card 01). Or retouch the flecks on card 01's photo. |
| 11 | MINOR | slide 02 / card 01 | Method step 2 vs list | The list says "Vanilla bean, split" and step 2 says "vanilla pod and scraped seeds": two names for one ingredient on one card (rule 4.1: name ingredients as they appear in the list; E15). | "Heat the cream, milk, sugar, vanilla bean and scraped seeds to 80–85 °C (176–185 °F). Do not boil." |
| 12 | MINOR | slide 11 / card 10 vs slide 09 / card 08 | Ingredient name | "Raspberry purée, sieved" (08) vs "Blueberry purée" (10), though card 10's tip 2 also says to sieve it: the same preparation is written two ways (rule 2.1: preparation after a comma; E15). | Card 10 line 4: "Blueberry purée, sieved" (23 characters). Tip 2 can stay. |

## What I checked and found correct
- **A. Slide text vs content file:** I opened all 12 slides and read every line at 2x against `content/pannacotta.json`:
  97 ingredient lines (UK and US), 50 steps and 30 tips. All are present, identical to the file, and none is clipped,
  overlapping or truncated. "Serves 6" is on every card. Card number, title, tagline and photo belong together
  (slide 02 = 01 vanilla ... slide 11 = 10 blueberry), and the header reads "10 PANNA COTTA VARIATIONS" on every card.
  Cover: "10", PANNA COTTA / Variations, RECIPE CARDS pill, "From classic vanilla to matcha and mango.", badges EASY /
  Home recipes, 25 MIN / + 6 h to set, 10 RECIPES / Full recipe cards, swipe cue with arrow, @easy_recipes_simple.
  Closing: all 10 thumbnails are the current photos, in order 01-10, named by each card's `short` ("Blueberry" after the
  rename). The heading, save / share / follow lines and the handle are all there.
- **B. Recipe completeness:**
  - Every listed item is used in its method or is a garnish, and every ingredient the method names is listed. The
    exception is the matcha dust (finding 5).
  - Sauce colours are right: amber caramel, dark ganache, pale pistachio, near-black espresso caramel, pale-gold coconut
    caramel, orange mango, deep-green matcha, ruby raspberry, golden passion fruit with seeds, violet compote with whole
    berries.
  - Dessert colours are plausible for the ingredients. Vanilla seed specks appear only on card 01 and the cover.
  - Garnish counts: espresso 4 beans = tip 3; mango 3 cubes + mint; raspberry 2 berries + mint; passion fruit has one
    dollop of seeded sauce (tip 3).
  - Every card has 5 steps in working order and 3 tips. Every base step 2 reads "80–85 °C (176–185 °F). Do not boil."
    Bloom is 10 minutes and the chill is 6 hours or overnight.
  - Cues: to amber, until steaming (01, 02, 03, 05), until the sugar dissolves, simmer 1 / 3 / 5 minutes, until some
    burst. "Serves 6" = "6 lightly oiled 120 ml (½ cup) moulds" on all 10.
  - No tip is repeated across cards. The turn-out and gelatin-sheet tips appear once, on card 01.
- **C. Quantities and conversions:**
  - Base totals are 724-780 g, so portions are 121-130 g (3.3: 110-130 g). Cards 08 and 10 come to about 124 ml a
    mould, which fills a ½-cup mould to the brim with a spoonful left over. I noted this but did not make it a finding.
  - Gelatin is 1.18-1.30%. Card 02 is 0.91% and card 09 is 1.07%, both with set_notes. Bloom water is 5 x the gelatin
    on every card.
  - Sugar is 7.8-10.2%. Card 02 is 6.5% and card 09 is 5.3%, because the chocolate adds sugar.
  - Sauces are 150-190 g. Card 01 is 212 g, the rules' own example in 2.7.
  - Every gram figure in a step or tip has its US measure ("9 g = 1 tbsp", "120 g (½ cup)", "120 ml (½ cup)").
  - US spot-checks by my own arithmetic against `tools/us_measures.py` (tsp = 1/48 cup). All 26 are within 8%; the
    largest error is 6.7%.

    | Ingredient | Grams | Working | US on card | Error |
    |---|---|---|---|---|
    | Heavy cream | 400 g | 1.681 cups | 1⅔ cups | 0.8% |
    | Heavy cream | 200 g | 40.3 tsp | ⅔ cup + 3 tbsp (41 tsp) | 1.6% |
    | Heavy cream | 100 g | 20.2 tsp | ¼ cup + 3 tbsp (21 tsp) | 4.1% |
    | Heavy cream | 90 g | 18.2 tsp | ¼ cup + 2 tbsp | 0.8% |
    | Whole milk | 200 g | 39.3 tsp | ¾ cup + 1 tbsp | 0.9% |
    | Whole milk | 170 g | 33.4 tsp | ⅔ cup | 4.3% |
    | Whole milk | 100 g | 19.7 tsp | ⅓ cup + 1 tbsp | 3.4% |
    | Sugar | 60 g | 14.4 tsp | ¼ cup + 2½ tsp | 0.7% |
    | Sugar | 40 g | 9.6 tsp | 3 tbsp | 6.3% |
    | Sugar | 15 g | 3.6 tsp | 1 tbsp + ½ tsp | 2.8% |
    | Gelatin | 7 g | 2.41 tsp | 2½ tsp | 3.6% |
    | Gelatin | 10 g | 3.45 tsp | 1 tbsp + ½ tsp | 1.5% |
    | Water | 35 g | 7.09 tsp | 2½ tbsp | 5.8% |
    | Coconut milk | 400 g | 1.660 cups | 1⅔ cups | 0.4% |
    | Coconut milk | 100 g | 19.9 tsp | ⅓ cup + 1 tbsp | 4.6% |
    | Desiccated coconut | 10 g | 10 / 85 x 48 = 5.65 tsp | 2 tbsp | 6.3% |
    | Pistachio paste | 70 g | 10.8 tsp | 3½ tbsp | 2.5% |
    | Mango purée | 200 g | 38.4 tsp | ⅔ cup + 2 tbsp | 1.0% |
    | Blueberries | 150 g | 150 / 155 cups | 1 cup | 3.3% |
    | Raspberries | 150 g | 150 / 120 cups | 1¼ cups | 0% |
    | Lemon juice | 10 g | 2.14 tsp | 2 tsp | 6.7% |
    | White chocolate | 20 g | 0.705 oz | ¾ oz | 6.3% |
    | Butter | 20 g | 4.23 tsp | 1½ tbsp | 6.4% |
    | Matcha | 8 g | 4 tsp | 1 tbsp + 1 tsp | 0% |
    | Espresso (tip) | 120 g | 24.3 tsp | ½ cup | 1.3% |
    | Flaky sea salt | 2 g | 0.74 tsp | ¾ tsp | 1.3% |

  - Real-world cross-checks: USDA puts blueberries at about 148 g a cup and raspberries at about 123 g. Published
    weighings of Maldon-type flaky salt run from about 2 to 3.7 g a teaspoon, so ¾ tsp for 2 g is inside that spread.
- **D. Food safety:**
  - Mango is tinned in the base and the coulis, and the card says so (tip 1, with the simmer-fresh alternative). The
    fresh mango cubes are diced just before serving (tip 3). There is no other enzyme fruit.
  - Gelatin always goes in off the heat, and no base is boiled.
  - The mango, raspberry and blueberry purées go in after 5 minutes' cooling. Passion fruit is in the sauce only.
  - All three caramels (01, 04, 05) say "slowly" when the liquid goes in, and card 04 also has the spitting tip.
  - There is a 3-second hot-water dip to turn out, no raw egg and no alcohol.
  - The caption, which this review was not given, still needs the allergens (milk, pistachio, soy lecithin in
    chocolate), "contains gelatin, not vegetarian" and the AI label.
- **E. Consistency and house rules:**
  - "Heavy cream (35%)", "Whole milk", "Gelatin (200 bloom)", "Cold water", "Coconut milk (full-fat)",
    "Pistachio paste (100%)", "Matcha (culinary grade)" and "Dark chocolate (70%)" are the same on every line.
  - "Choc shavings" / "shavings" and "choc coffee beans" now match between the lists and the tips. The exceptions are
    findings 11 and 12.
  - Spelling is UK throughout (flavour, colouring, moulds, tinned, purée, desiccated).
  - All 10 flavours, short names and taglines are different, and each card has its own garnish. °C always comes with
    °F.
  - Every slide uses theme A fonts and the "Quick Tips" panel.
  - Every photo has the seamless cream background, the same high three-quarter angle and light, the ivory coupe plate
    with a thin gold rim, the flat-topped pudding shape that the brief now documents as the house "dome", and a glossy,
    even sauce pool.
  - No photo has spoons, hands, cameras, props or text.
  - The cover is the whole vanilla dessert, untouched, with no spoon and no bite.

## Round 2 follow-up (reviews/pannacotta_2026-12-07_r2.md)
| R2 # | Round-2 problem (short) | Status | Evidence now |
|---|---|---|---|
| 1 | MAJOR: card 02 garnish is looped ribbons; line "shavings" vs tip "curls" | PARTLY | The words now agree ("Choc shavings, sea salt" and tip 2 "For shavings, run a peeler..."), and the loops are gone. The photo now shows four large, flat, thick shards, still not peeler shavings (finding 1, MAJOR). |
| 2 | Card 02 tip 3 still says "dome" | FIXED | "Serve the sauce just warm, not hot, so the panna cotta keeps its shape." |
| 3 | Card 02 sauce chocolate not chopped | FIXED | Step 5: "pour steaming cream over the chopped chocolate; stir until glossy, then cool 10 minutes." |
| 4 | Cards 01 / 05: "warm" cream / coconut milk with no heating cue | FIXED | 01: "slowly whisk in steaming cream, butter, half the salt". 05: "slowly add steaming coconut milk". (Card 04 has the same gap: new finding 3.) |
| 5 | No sauce cooling time on 01, 02, 04, 05, 09, 10 | FIXED | 01, 04, 05 and 09 "cool 15 minutes"; 02 "cool 10 minutes"; 10 "cool 20 minutes". (Card 07, not in that list, has no final cooling: new finding 2.) |
| 6 | Card 04 beans read as truffles, about a third of the top | PARTLY | Now oval and visibly chocolate-coated, 4 = tip 3, but still about a third of the width of the top (finding 7). |
| 7 | "to finish" used for fixed amounts (24 beans, 20 g white chocolate) | FIXED | Card 07 line 4 is "White chocolate 20 g / ¾ oz". Card 04 keeps "Choc coffee beans, cocoa / to finish" with "4 each" in tip 3, which the revised rule 3.1 now allows by name. (Side effect: the matcha dust left the list, finding 5.) |
| 8 | Same ingredient, different names (White choc, choc beans, shavings / curls, salt) | FIXED | "White chocolate" (07) / "White chocolate, chopped" (09); "Choc coffee beans" in the line and tip 3; "shavings" in the line and tip 2; card 02 "sea salt" matches its tagline. |
| 9 | Card 05 coconut chips brain-textured; zest like spring onion | PARTLY | By decision the garnish is now toasted desiccated coconut, so the chip artefacts are gone. But the coconut reads as rice or noodle pellets and the zest still reads as chopped chives (finding 4). |
| 10 | Card 07 shard with glyph-like engraving; matcha dust a coarse crust | PARTLY | The shard is now plain, with no marks. The dust is still a coarse crust over the whole top with dots down the sides, and the shard is now a thick curved piece, not a flat snapped shard (finding 6). |
| 11 | Specks on raspberry, blueberry (5-8) and pistachio (2-3) domes | PARTLY | Down to 3 tiny specks on each of the three, at identical positions, so they come from the clean base (finding 8). |
| 12 | "Wild Blueberry": photo berries are cultivated size; tip 3 | FIXED | By decision the card is "Blueberry" (title, line "Blueberries", closing "Blueberry"). Tip 1 "Wild blueberries give the deepest colour, but any blueberries work."; tip 3 "Serve the compote cool, with a few berries on top." Now consistent with the cultivated-size berries in the photo. |
| 13 | Passion fruit: "about 5" fruit too few for 120 g | FIXED | Tip 1: "Wrinkled passion fruit are the ripest; you need 6 to 8 for the sauce." |
| 14 | Card 07 white-chocolate tip: no gentle melt, no set time | FIXED | Tip 3: "Spread gently melted white chocolate thin on paper; chill 10 minutes, snap." The 20 g / ¾ oz is now in the list. |
| 15 | Dish brief: 3 beans; "dome" wording | FIXED | `dishes/pannacotta.md` flavour table: "4 chocolate-coated coffee beans each". Its "Serving form" section now explains that in the approved photos (D5, D8) the dome is the flat-topped pudding-mould shape, and that the steps name the mould by size. |
