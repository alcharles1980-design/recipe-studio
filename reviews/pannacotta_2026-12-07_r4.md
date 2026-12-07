# Independent review: pannacotta (2026-12-07, round 4)
Verdict: PASS
Checked: 12 slides, 10 cards, 96 ingredient lines, 20 US conversions spot-checked
Findings: 0 BLOCKER, 0 MAJOR, 10 MINOR. Round 3 follow-up: 8 FIXED, 3 PARTLY, 1 NOT FIXED.

Precheck: `slides/pannacotta/precheck.json` says PASS (0 fails; 1 warning: card 02 gelatin 0.91%, covered by its
set_note). Its `content_sha256` (9da64f93...b57c8aa) equals `sha256sum content/pannacotta.json`. File times: content
and photos 04, 05, 07 at 03:53:47, slides 03:53:54-56, precheck 03:53:57, so every slide was rendered from the current
content and photos. `tools/validate.py` (run read-only) gives 0 FAIL, 1 WARN (the same one). `pytest tests/` (run without
cache) gives 35 passed. `tools/us_measures.py show` reproduces every stored US value.

Nothing is wrong or unsafe, and no information a cook needs is missing, so this is a PASS. The ten findings are polish:
four are photo details (three of them left over from round 3), three are one-line text fixes, and three are naming.

| # | Severity | Slide / card | Field | Problem | Suggested fix |
|---|---|---|---|---|---|
| 1 | MINOR | slide 03 / card 02 Dark Chocolate | Sauce & garnish line 3 and tip 2 | "Choc shards, sea salt / to finish" gives no amount or count for the shards. Tip 2 says "snap a thin bar of dark chocolate into small triangles" but not how many. The photo shows 4 shards. Rule 3.1 allows `to finish` for a combined line only when a tip gives the exact count, as card 04 does ("Top each with 4 choc coffee beans"). Card 07's shard chocolate has its own 20 g line. The cook also has to buy a third piece of chocolate that no line counts. | Tip 2: "Snap a thin bar of dark chocolate into small triangles; 4 on each." (about 66 characters) |
| 2 | MINOR | slide 03 / card 02 Dark Chocolate | Photo | (a) The dome still shows the clean base's tiny dark specks: 3-4 on the upper left side, 1 on the right, 1 low on the left. They are visible at 3-4x, and hard to see at phone size on brown. This photo is from v4 (the clean base before retouching). (b) The shards have scratched faces with reddish flecks. A plain snapped bar has smooth faces. | Retouch the specks (the same OpenCV inpaint as 08 / 10). Accept the shard texture, or smooth it in the same pass. |
| 3 | MINOR | slide 08 / card 07 Matcha | Tip 1 vs sauce line and step 5 | "Mix matcha into the sugar to stop lumps; keep a pinch back to sift on top." Mixing into the sugar is step 2, for the base's 8 g, so the pinch reads as coming from the base. The brief and rule 2.4 say it comes from the sauce's 5 g. Step 5 says "whisk in the matcha" (all of it). Either way works, but the card and the brief disagree. | Tip 1: "Keep a pinch of the sauce's matcha back to sift over each top." Step 2 already says to mix the matcha into the sugar. |
| 4 | MINOR | slide 08 / card 07 Matcha | Photo: matcha dust | The white chocolate shard is now right. The dust is still a thick, cratered crust over the whole top, and green dots run down the sides to about two thirds of the way to the pool. A pinch sifted on top gives a fine, light dusting on the top only. A coat this heavy on six tops would need more than a pinch. | Regenerate with "a fine, light, even sifted dusting of matcha on the flat top only, sides smooth and clean", or accept. |
| 5 | MINOR | slide 06 / card 05 Coconut & Lime | Photo: garnish | The zest is gone, which is right. At 2-4x, though, the toasted desiccated coconut is still a pile of plump, smooth, worm-shaped strands, pale cream with some golden ones. They read as noodles or rice more than fine, dry, golden shreds. It looks acceptable at phone size. | Regenerate with the 5.5 wording ("fine, dry, golden-brown shreds, as fine as grated parmesan"), or accept. |
| 6 | MINOR | slide 05 / card 04 Espresso | Photo: garnish | The 4 beans match tip 3 and are smaller than in round 3. Each is still about a quarter of the width of the top (about 105-115 px on a top about 410 px wide in the 1792 px photo). The 5.5 lesson says about a fifth. They are smooth, glossy ovals, closer to mini eggs than to coffee beans. | Accept, or regenerate with "each about one fifth of the width of the top". |
| 7 | MINOR | slide 02 / card 01 and slide 01 cover | Photo: caramel shard, and the cover's tabletop | (a) Round 3 #10 is unchanged. Both shards are opaque and crumbly, with pale, oval, seed-like flecks, so they read as sesame or nut brittle. The recipe makes plain caramel. (b) The cover has one small crumb on the tabletop, left of the plate (slide 01 at about x 197, y 1244; cover.jpg at about x 300, y 885). | The cover is Albert's pick (D8): accept it, and make the caption's allergen line exact (no nuts or sesame on card 01). Retouch the crumb, which is one spot. |
| 8 | MINOR | slides 09, 11 / cards 08, 10 | Base line 4 (purée) | "Raspberry purée, sieved 150 g" and "Blueberry purée, sieved 150 g" do not say how much fruit makes the purée. Card 08's tip 1 implies the cook makes it ("Frozen raspberries work well for both the purée and the coulis"). The sauce lines list only the coulis or compote berries (150 g), so a cook shopping from the card buys too little fruit. | 08 tip 1: "Blend 180 g (1½ cups) raspberries, fresh or frozen; sieve for the purée." 10 tip 2: "Blend 200 g (1¼ cups) blueberries; sieve well so the cream stays smooth." Both under 80 characters. US amounts: 180 / 120 g a cup; 200 / 155 g a cup. |
| 9 | MINOR | slide 11 / card 10 Blueberry | Sauce & garnish line 4 | "Blueberries, mint / to finish" uses the same word as line 1 ("Blueberries 150 g"), so one list has two "Blueberries" lines. The other fruit cards say "Fresh raspberries, mint" (08) and "Fresh mango, mint" (06). | "Fresh blueberries, mint" (23 characters). |
| 10 | MINOR | slide 06 / card 05 Coconut & Lime | Tagline | "Tropical coconut with toasted coconut and lime." says "coconut" twice. Since the zest left the photo, "with ... lime" also reads as a topping the photo doesn't show. | For example: "Creamy coconut with a hint of lime and a toasted crunch." |

## What I checked and found correct
- **A. Slide text vs content file:**
  - I opened all 12 slides. I read every ingredient list, method and tips panel cropped at 2x against
    `content/pannacotta.json`: 96 ingredient lines (UK and US), 50 steps and 30 tips. All are present and identical to
    the file, and none is clipped, overlapping or truncated. Steps 01/5, 04/5 and 05/5 wrap to three lines inside the
    column.
  - "Serves 6" and the UK / US column labels are on every card. Counts ("1", "1 lime") and "to finish" are shown once,
    across both columns.
  - Card number, title, tagline and photo belong together, slide 02 = 01 Vanilla through slide 11 = 10 Blueberry.
    Every card has the header "10 PANNA COTTA VARIATIONS" and the handle.
  - Cover: "10", PANNA COTTA / Variations, the RECIPE CARDS pill, "From classic vanilla to matcha and mango.", the
    badges EASY / Home recipes, 25 MIN / + 6 h to set and 10 RECIPES / Full recipe cards, the swipe cue with its arrow,
    and @easy_recipes_simple.
  - Closing: all 10 thumbnails are the current photos (new shards, halved pistachios, coconut without zest, the new
    matcha shard), in order 01-10, named by each card's `short`. The heading, the save / share / follow lines and the
    handle are all there.
- **B. Recipe completeness:**
  - Every listed item is used in its method or is a garnish named in a tip, and every ingredient a method names is
    listed. The one gap in counts is finding 1.
  - Garnish in the photos matches the lines. 01: one caramel shard with salt. 02: 4 shards with salt. 03: about 15-17
    halved pistachios. 30 g / 6 = 5 g, about 7-8 kernels, so the count fits. 04: 4 coated beans = tip 3, plus cocoa.
    05: toasted coconut only, with the lime strained out. 06: mango cubes and mint. 07: one flat white chocolate shard
    and matcha. 08: 2 raspberries and mint. 09: one dollop of seeded sauce, about 1 tsp, which fits "save 2 tbsp" for 6.
    10: about 7 berries and mint, plus whole berries in the compote.
  - Colours are plausible. Vanilla specks appear only on card 01 and the cover. At 2-3x, the domes of 03, 04, 05, 06, 07,
    08, 09 and 10 are clean (02: finding 2).
  - Every card has 5 steps in working order. Every base heats to "80–85 °C (176–185 °F). Do not boil." The bloom is 10
    minutes and the chill is 6 hours or overnight. Serves 6 = 6 moulds of 120 ml (½ cup) on all 10.
  - Every hot sauce ends with a cooling time after its last addition: 15 / 10 / 15 / 15 / 15 / – / 10 / 15 / 15 / 20
    minutes (06 is an uncooked coulis). Every liquid that goes into caramel is "steaming".
  - Every card has 3 tips, and none is repeated across cards. The turn-out and gelatin-sheet tips appear once, on card
    01.
- **C. Quantities and conversions:**
  - Base totals are 724-780 g, so portions are 121-130 g (rule 3.3: 110-130 g).
  - Gelatin is 1.18-1.30%. Card 02 is 0.91% and card 09 is 1.07%, both with set_notes. Bloom water is 5 x the gelatin
    on all 10.
  - Sugar is 7.8-10.2%. Card 02 is 6.5% and card 09 is 5.3%, because the chocolate adds sugar.
  - Sauces are 135-212 g.
  - Cards 08 and 10 come to about 124 ml a portion, so a ½-cup mould is filled to the brim, with a spoonful left over.
    I noted this but, like round 3, did not make it a finding.
  - Every gram figure in a step or tip carries its US measure.
  - I worked out 20 US amounts myself (tsp = 1/48 cup, densities from `tools/us_measures.py`). All are within 8%, and
    the largest error is 6.7%:
    - cream 400 g = 1.681 cups (1⅔); cream 350 g = 1.471 (1½); cream 30 g = 6.05 tsp (2 tbsp)
    - milk 180 g = 0.738 cup (¾)
    - sugar 80 g = 19.2 tsp (⅓ cup + 1 tbsp = 19); sugar 30 g = 7.2 tsp (2½ tbsp = 7.5)
    - pistachio paste 40 g = 6.15 tsp (2 tbsp); pistachios 30 g = 0.25 cup (¼)
    - espresso 60 g = 0.253 cup (¼)
    - mango purée 150 g = 28.8 tsp (½ cup + 2 tbsp = 30)
    - water 50 g = 10.1 tsp (3½ tbsp); water 80 g = 0.338 cup (⅓); water 40 g = 8.1 tsp (2 tbsp + 2 tsp)
    - matcha 5 g = 2.5 tsp; gelatin 8 g = 2.76 tsp (2¾)
    - white chocolate 60 g = 2.12 oz (2); dark chocolate 60 g = 2.12 oz (2)
    - passion fruit pulp 120 g = ½ cup; lime juice 10 g = 2.14 tsp (2); flaky salt 2 g = 0.74 tsp (¾)
  - Outside checks: King Arthur's chart lists pistachio paste at 78 g per ¼ cup, which matches the tool. USDA's berry
    weights (about 123 g a cup for raspberries, 148 g for blueberries) agree.
  - Doc note, not on the post: `skill/references/3_quantities.md` 3.7 still says "coconut flakes 60 g/cup", while the
    tool and card 05 use desiccated coconut at 85 g a cup.
- **D. Food safety:**
  - Mango is tinned in the base and the coulis, and the card says so (tip 1, with the simmer-fresh alternative). The
    fresh mango cubes are diced just before serving.
  - Gelatin always goes in off the heat, and no base is boiled.
  - The mango, raspberry and blueberry purées go in after 5 minutes' cooling. Passion fruit is in the sauce only, warmed.
  - All three caramels say "slowly", and card 04 also has the spitting tip.
  - Matcha is never heated above 85 °C in the base. Its sauce is whisked in after the syrup has cooled 5 minutes.
  - No raw egg and no alcohol.
  - The caption, which this review was not given, still needs: allergens (milk, pistachio, soy lecithin in the
    chocolates), "contains gelatin, not vegetarian", and the AI label.
- **E. Consistency and house rules:**
  - "Heavy cream (35%)", "Whole milk", "Sugar", "Gelatin (200 bloom)", "Cold water", "Coconut milk (full-fat)",
    "Pistachio paste (100%)", "Matcha (culinary grade)" and "Dark chocolate (70%)" are the same wherever they appear.
    Each method uses its list's words ("vanilla bean", "purée", "chopped chocolate").
  - Small exceptions I note but don't raise as findings:
    - Card 02's line has no ", chopped", while card 09's does. ", chopped" would push card 02's line past 24
      characters.
    - "Flaky sea salt" (01) vs "sea salt" (02), which round 2 accepted to match card 02's tagline.
    - "Gelatin" is the house name by rule 2.1 (UK shops often say "gelatine").
  - Spelling is UK throughout (flavour, colouring, moulds, tinned, desiccated, purée).
  - All 10 flavours, short names and taglines are different, and each card has its own garnish.
  - Theme A fonts and the "Quick Tips" panel are on every card.
  - Every photo has the seamless cream background, the same high three-quarter angle and light, and the ivory coupe
    plate with a thin gold rim. Every dessert is the flat-topped pudding "dome" (as the brief documents it) in a glossy,
    even pool.
  - No photo has spoons, hands, cameras, props or text. The cover is the whole vanilla dessert, untouched, with no spoon
    and no bite; its one crumb is in finding 7.
  - The curled highlight at the left edge of the pools on 01, 07, 08 and 10 is the master's shared reflection, not an
    object.

## Round 3 follow-up (reviews/pannacotta_2026-12-07_r3.md)
| R3 # | Round-3 problem (short) | Status | Evidence now |
|---|---|---|---|
| 1 | MAJOR: card 02 photo shards vs "shavings" line and peeler tip | FIXED | The words now match the photo, as round 3 suggested: line "Choc shards, sea salt", tip 2 "For shards, snap a thin bar of dark chocolate into small triangles." The photo shows 4 flat, thin, angular pieces. What's left (no count; streaked faces) is in findings 1 and 2. |
| 2 | Card 07 step 5: no cooling after the matcha goes in | FIXED | "...cool 5 minutes, whisk in the matcha; cool 10 minutes." |
| 3 | Card 04 step 5: no heating cue for the espresso and cream | FIXED | "...slowly whisk in the espresso and cream, both steaming; cool 15 minutes." |
| 4 | Card 05 coconut looks like rice or noodles; zest looks like chives | PARTLY | The photo was retaken (v7 05_coconut_a_s1), and by decision the zest is gone from both the photo and the list (lime only in the cream, strained out), so the chives are gone. The coconut is still plump, worm-shaped strands at 2-4x (finding 5). |
| 5 | Card 07 matcha dust not in any list | FIXED | Sauce line 3 is "Matcha (culinary grade) 5 g / 2½ tsp", and tip 1 ends "keep a pinch back to sift on top". Which matcha the pinch comes from is a new point (finding 3). |
| 6 | Card 07 coarse matcha crust with dots down the sides; thick curved shard | PARTLY | The photo was retaken (v7). The shard is now one flat, thin, plain piece lying on the top, which is right. The dust is still a coarse crust over the whole top, with dots about two thirds of the way down the sides (finding 4). |
| 7 | Card 04 beans about a third of the top | PARTLY | The photo was retaken (v7). There are 4 beans (= tip 3), smooth and chocolate-coated, now about a quarter of the top's width, still above the fifth target (finding 6). |
| 8 | Specks on the pistachio, raspberry and blueberry domes | FIXED | 03 was remade from the retouched base (v6 00_clean_r). 08 and 10 had their specks inpainted. All three domes are clean at 2-3x. The same base specks remain on 02, which round 3 did not list (finding 2). |
| 9 | Card 03 chopped pistachios look like candy blocks | FIXED | The photo was retaken (v6) as "Pistachios, halved": matte kernels with green and yellow cut faces and thin purple-brown skins. About 15-17 halves, which fits 30 g / 6. The line, tip 3 ("Halve the pistachios...") and the brief agree. |
| 10 | Card 01 / cover shard reads as sesame or nut brittle | NOT FIXED | 01_vanilla.jpg (02:06:59) and cover.jpg (02:07:00) are unchanged, and both shards still show pale, seed-like flecks at 2-4x. Round 3's own fix was to accept it (D8) and keep the caption's allergen line exact (finding 7). |
| 11 | Card 01 "vanilla pod" in step 2 vs "Vanilla bean" in the list | FIXED | Step 2: "Heat the cream, milk, sugar, vanilla bean and scraped seeds to 80–85 °C (176–185 °F). Do not boil." |
| 12 | Card 10 "Blueberry purée" without ", sieved" | FIXED | Line 4: "Blueberry purée, sieved 150 g / ½ cup + 2 tbsp", matching card 08 and tip 2. |
