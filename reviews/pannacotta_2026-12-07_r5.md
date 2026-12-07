# Independent review: pannacotta (2026-12-07, round 5, confirmation)
Verdict: PASS
Checked: 12 slides, 10 cards, 96 ingredient lines, 24 US conversions spot-checked
Findings: 0 BLOCKER, 0 MAJOR, 1 MINOR. Round 4 follow-up: 5 FIXED, 3 ACCEPTED, 2 split (fix part FIXED, photo part ACCEPTED), 0 NOT FIXED.

Precheck: `slides/pannacotta/precheck.json` says PASS (0 fails; 1 warning: card 02 gelatin 0.91%, covered by its
set_note). Its `content_sha256` (c5ca71ba...9b3386) equals `sha256sum content/pannacotta.json`. File times (ET): content,
`02_chocolate.jpg`, `cover.jpg` and SOURCES.md at 04:05:25; slides 04:05:53-56; precheck 04:05:56. Every slide was rendered
from the current content and photos. `tools/validate.py` (read-only) gives 0 FAIL, 1 WARN (the same one).
`pytest tests/` (no cache) gives 36 passed. `tools/us_measures.py show` reproduces every stored US value.

Nothing is wrong or unsafe, and no information is missing, so this is a PASS. The one finding is a one-number change.

| # | Severity | Slide / card | Field | Problem | Suggested fix |
|---|---|---|---|---|---|
| 1 | MINOR | slide 09 / card 08 Raspberry | Quick Tip 1 (fruit for the purée) | "Blend 180 g (1½ cups) raspberries...; sieve for the purée" has to give the base's "Raspberry purée, sieved 150 g". That needs about 83% of the berry weight to pass the sieve. Published home yields are lower. Joy of Baking: a 340 g bag of frozen raspberries, pressed through a sieve, gives about ¾ cup with 50 g sugar in it. Rose Levy Beranbaum (The Baking Bible): the same 340 g bag gives the drained juice plus ½ cup / 113 g of sieved pulp. Seeds and the pulp stuck to them usually take about 20-35%, so 180 g gives roughly 120-145 g. The cook comes up 5-30 g short and must blend more berries or take some from the coulis's 150 g. The dessert still sets with a little less purée (slightly firmer and paler), so this is not MAJOR. The blueberry figure is fine: 200 g needs about 75% through the sieve, and blueberries lose only skins and a little pulp. | Card 08 tip 1: "Blend 220 g (1¾ cups) raspberries, fresh or frozen; sieve for the purée." That is 72 characters, and the tool gives 1¾ cups for 220 g (1.83 cups, 4.5%). The minimum change would be 200 g (1⅔ cups). |

## The changes since round 4, checked one by one
- **Card 02 tip 2:** the slide reads "Snap a thin bar of dark chocolate into small triangles; 4 on each." The photo shows
  exactly 4 shards (checked at 4x), and so does the card 02 thumbnail on the closing slide. Rule 3.1 is now met: the
  "to finish" line gets its count from a tip, as card 04 does.
- **Card 02 photo:** I checked the dome at 3-6x and with an automatic local-contrast scan. The dark specks round 4 listed
  (upper left, right, low left) are gone, and the retouching left no smears or patches. One pin-point pale dot is left
  (02_chocolate.jpg at about x 904, y 473; slide 03 at about x 545, y 615). It is visible only at 6x and cannot be seen at
  phone size, so it is not a finding.
- **Card 07 tip 1:** the slide reads "Keep a pinch of the sauce's matcha back to sift over each top." The tip, the sauce
  line "Matcha (culinary grade) 5 g" and rule 2.4 now agree. Step 2 still tells the cook to mix the base's matcha into the
  sugar, so nothing was lost.
- **Card 08 tip 1 / card 10 tip 2:** both are on the slides, one line each, within the panel. The US amounts are mine:
  180 g ÷ 120 g a cup = 1.50 cups, so "1½ cups" is exact (USDA 123 g a cup gives 1.46). 200 g ÷ 155 g a cup = 1.29
  cups, so "1¼ cups" is 3.1% off (7.4% at USDA's 148 g, still within 8%). The tool would print the same two values.
  Whether the fruit gives 150 g: blueberries yes (about 75% needed); raspberries probably not (finding 1).
- **Card 10 garnish line:** the slide reads "Fresh blueberries, mint / to finish" (23 characters), matching "Fresh raspberries,
  mint" (08) and "Fresh mango, mint" (06). It no longer repeats line 1, "Blueberries 150 g".
- **Card 05 tagline:** the slide reads "Creamy coconut with a hint of lime and a toasted crunch." It is one line, not clipped,
  and differs from every other tagline. It no longer says "coconut" twice. "Hint of lime" fits lime used only in the cream,
  and "toasted crunch" fits the toasted coconut in the photo and tip 2.
- **Cover photo:** cover.jpg at about x 300, y 885 (slide 01 at about x 197, y 1244), checked at 4x: the crumb is gone,
  and the tabletop is smooth, with no patch or seam. The rest of the tabletop is clean. The closing slide's 01 thumbnail
  is made from 01_vanilla.jpg, not cover.jpg, so the crumb was never on it. That thumbnail's tabletop is clean too.

## Round 4's accepted photo polish: is accepting it still fair?
Yes, for all five. None of them makes a card wrong, and all read correctly at phone size.
- **Matcha dust (card 07):** at 2.5x it is a dense, cratered coat, with fine dots about two thirds of the way down the
  sides. At slide size it reads as a sifted matcha top. The dots on the sides slightly contradict "over each top". This
  is polish only.
- **Coconut (card 05):** this is the weakest of the five. At 3.5x the strands are plump and noodle-like, and at slide size
  it reads as a golden sprinkle. Accepting it is fair. A retry with the 5.5 wording costs about $0.20, which is under the $1
  limit, if Albert wants it sharper.
- **Bean size (card 04):** about a quarter of the top's width. That is actually realistic: a chocolate-coated espresso
  bean is about 1.2-1.5 cm, and a 120 ml dome top is about 5-6 cm. Fair to accept.
- **Card 01 / cover shard flecks:** pale, seed-like flecks that can read as brittle. The cover is Albert's pick (D8), and
  the recipe has no nuts or sesame, so there is no safety issue. The caption's allergen line must stay exact. Fair to
  accept.
- **Card 02 shard faces:** scratched texture with reddish flecks. At slide size they read as rustic snapped chocolate.
  Fair to accept.

## What I checked and found correct
- **A. Slide text vs content file:**
  - I opened all 12 slides and read every list, method and tips panel against `content/pannacotta.json`, cropping the
    changed tips, the card 05 tagline and the card 10 sauce list at 2x.
  - That covers 96 ingredient lines (UK and US), 50 steps and 30 tips. All are present and identical to the file, and none
    is clipped, overlapping or truncated. Steps 01/5, 04/5 and 05/5 wrap to three lines inside the column. Every tip fits
    on one line inside the panel.
  - "Serves 6" and the UK / US labels are on every card, and counts and "to finish" span both columns.
  - Card number, title, tagline and photo belong together, slide 02 = 01 Vanilla through slide 11 = 10 Blueberry.
  - Cover: "10", PANNA COTTA / Variations, the RECIPE CARDS pill, the subtitle, the badges Easy / 25 min + 6 h to set /
    10 Recipes, the swipe cue with its arrow, and the handle.
  - Closing: all 10 current thumbnails in order, named by each card's `short`, with the heading, the save / share / follow
    lines and the handle.
- **B. Recipe completeness:**
  - Every listed item is used in its method or is a garnish counted or described in a tip. Every ingredient a method
    names is listed.
  - The garnish in the photos matches the lines:
    - 01: one shard with salt.
    - 02: 4 shards with salt (= tip 2).
    - 03: halved pistachios.
    - 04: 4 coated beans with cocoa (= tip 3).
    - 05: toasted coconut only.
    - 06: mango cubes and mint.
    - 07: one white chocolate shard and matcha.
    - 08: 2 raspberries and mint.
    - 09: a dollop of seeded sauce.
    - 10: about 7 blueberries and mint.
  - Colours are plausible. Vanilla specks appear only on 01 and the cover.
  - Every card has 5 steps in working order. Every base heats to "80–85 °C (176–185 °F). Do not boil." Each has a
    10-minute bloom and a chill of 6 hours or overnight, and 6 moulds of 120 ml (½ cup) = Serves 6.
  - Every hot sauce ends with its cooling time. Every card has 3 tips, none repeated across cards.
- **C. Quantities and conversions:**
  - Base totals are 724-780 g, so portions are 121-130 g. Gelatin is 1.18-1.30% (02 is 0.91% and 09 is 1.07%, both with
    set_notes), bloom water is 5x the gelatin, and sauces are 135-212 g.
  - Every gram figure in a tip carries its US measure: 120 g (½ cup), 180 g (1½ cups), 200 g (1¼ cups).
  - I worked out 24 US amounts myself (tsp = 1/48 cup, densities from `tools/us_measures.py`). All are within 8%; the
    largest error is 6.7%:
    - raspberries 180 g = 1.50 cups (1½); raspberries 150 g = 1.25 (1¼)
    - blueberries 200 g = 1.29 (1¼); blueberries 150 g = 0.97 (1)
    - cream 400 g = 1.68 (1⅔); cream 200 g = 40.3 tsp (⅔ cup + 3 tbsp = 41); cream 100 g = 20.2 tsp (¼ cup + 3 tbsp = 21)
    - coconut milk 400 g = 1.66 (1⅔); coconut milk 100 g = 19.9 tsp (⅓ cup + 1 tbsp = 19)
    - desiccated coconut 10 g = 5.6 tsp (2 tbsp, 6.2%)
    - milk 170 g = 0.70 cup (⅔); milk 160 g = 0.66 (⅔)
    - dark chocolate 100 g = 3.53 oz (3½); white chocolate 20 g = 0.71 oz (¾)
    - gelatin 7 g = 2.41 tsp (2½); gelatin 10 g = 3.45 tsp (1 tbsp + ½ tsp)
    - water 35 g = 7.1 tsp (2½ tbsp); water 80 g = 16.2 tsp (⅓ cup)
    - mango purée 200 g = 38.4 tsp (⅔ cup + 2 tbsp = 38)
    - sugar 60 g = 14.4 tsp (¼ cup + 2½ tsp); sugar 75 g = 18 tsp (¼ cup + 2 tbsp)
    - pistachio paste 70 g = 10.8 tsp (3½ tbsp); butter 20 g = 4.2 tsp (1½ tbsp); lime juice 10 g = 2.1 tsp (2)
    - espresso 120 g (tip) = 0.51 cup (½)
  - Round 4's doc note is fixed: 3_quantities.md 3.7 now says desiccated coconut 85 g a cup (chips 60).
- **D. Food safety:**
  - Mango is tinned in the base and the coulis, and the card says so; the fresh cubes are diced just before serving.
  - Gelatin always goes in off the heat, and nothing is boiled after it.
  - The mango, raspberry and blueberry purées go in after 5 minutes' cooling. Raspberry and blueberry are not enzyme
    fruits, so raw purée is fine.
  - All caramels say "slowly", and card 04 also has the spitting tip.
  - Matcha is never heated above 85 °C.
  - No raw egg, no alcohol.
  - The caption, which was not given to me, still needs: allergens (milk, pistachio, soy lecithin in the chocolates),
    "contains gelatin, not vegetarian", and the AI label.
- **E. Consistency and house rules:**
  - Ingredient names are the same on every card, and each method uses its list's words.
  - UK spelling throughout. All 10 flavours, short names and taglines are different, and each card has its own garnish.
  - Theme A fonts and "Quick Tips" on every card.
  - Every photo has the cream seamless background, the same angle and light, the ivory coupe with its thin gold rim, and
    the dome in a glossy pool.
  - No spoons, hands, cameras, props or text. The cover is the whole dessert, untouched, and now has no crumb.

## Round 4 follow-up (reviews/pannacotta_2026-12-07_r4.md)
| R4 # | Round-4 problem (short) | Status | Evidence now |
|---|---|---|---|
| 1 | Card 02: no shard count | FIXED | Tip 2: "Snap a thin bar of dark chocolate into small triangles; 4 on each." Photo: 4 shards. |
| 2 | Card 02 photo: (a) dome specks; (b) shard face texture | FIXED (a) / ACCEPTED (b) | (a) The dark specks are gone at 3-6x and in the contrast scan. One pale pin-point is left, visible only at 6x. (b) The texture is unchanged; fair to accept. |
| 3 | Card 07 tip 1: which matcha the pinch comes from | FIXED | "Keep a pinch of the sauce's matcha back to sift over each top." |
| 4 | Card 07 matcha dust heavy, dots on the sides | ACCEPTED | Photo unchanged (03:53:47). Reads as a sifted top at phone size; fair. |
| 5 | Card 05 coconut noodle-like at 2-4x | ACCEPTED | Photo unchanged. Fair; the weakest of the accepted items, and a retry would cost about $0.20. |
| 6 | Card 04 beans about a quarter of the top | ACCEPTED | Photo unchanged. The size is realistic for real coated beans; fair. |
| 7 | (a) Card 01 / cover shard flecks; (b) cover tabletop crumb | ACCEPTED (a) / FIXED (b) | (a) Unchanged (D8). (b) The crumb is inpainted, and the area is clean at 4x on cover.jpg and slide 01. |
| 8 | Cards 08 / 10: no fruit amount for the purée | FIXED | 08 tip 1 "Blend 180 g (1½ cups) raspberries...", 10 tip 2 "Blend 200 g (1¼ cups) blueberries...". US amounts are right. The raspberry weight is probably short of 150 g sieved (new finding 1). |
| 9 | Card 10 garnish "Blueberries, mint" | FIXED | "Fresh blueberries, mint / to finish". |
| 10 | Card 05 tagline says "coconut" twice | FIXED | "Creamy coconut with a hint of lime and a toasted crunch." |
