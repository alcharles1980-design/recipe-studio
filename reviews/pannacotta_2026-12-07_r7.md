# Independent review: pannacotta (2026-12-07, round 7: the caption pack)
Verdict: FAIL
Checked: 12 slides, 10 cards, 96 ingredient lines, 9 US conversions spot-checked
Findings: 0 BLOCKER, 1 MAJOR, 7 MINOR

Standout: the caption's allergen line leaves Dark Chocolate out of "Caffeine". The card has 160 g of 70% chocolate,
about 21 mg of caffeine a serving, roughly half the Espresso card's coffee. Everything else in the caption pack is
correct, and the fixes are wording only. The slides are unchanged and still pass.

Gate state:
- `slides/pannacotta/precheck.json` says PASS (0 fails; 1 warning, card 02 gelatin 0.91%, accepted in the content file).
- Its `content_sha256` 7e6d770b...935358cb equals `sha256sum content/pannacotta.json`, and it is the same hash round 6
  recorded, so the slide content is unchanged.
- Its `caption_sha256` af9525ed...c53d4fdb equals `sha256sum content/pannacotta_caption.json`.
- `caption.txt`, `alt_text.txt` and `POSTING.md` are byte-identical to what `tools/caption.py` builds now. I compared them
  in memory and wrote nothing.
- `python tools/caption.py check` gives 0 FAIL, 0 WARN: caption 1,161 characters, hook 73, 5 hashtags, 12 alt texts.
- `python tools/validate.py` gives 0 FAIL and 1 WARN (the accepted one). `python -m pytest -q tests/` gives 85 passed.

| # | Severity | Error id | Slide / card | Field | Problem | Suggested fix |
|---|---|---|---|---|---|---|
| 1 | MAJOR | E100 | Caption / card 02 Dark Chocolate | Allergen line, "Caffeine:" | The line reads "Caffeine: Espresso, Matcha." It leaves out Dark Chocolate, whose base (100 g) and sauce (60 g) use 70% chocolate. USDA FoodData Central 170273 gives 80 mg caffeine per 100 g for 70-85% dark chocolate, so the card has 128 mg, about 21 mg a serving before the shards. The Espresso card's 120 g of espresso is about 42 mg a serving. The line lists caffeine sources as if complete, so a parent or a pregnant reader would pick Dark Chocolate as the caffeine-free choice. Cause: `CAFFEINE = ['espresso', 'coffee', 'matcha']` in `tools/caption.py` has no chocolate or cocoa. | Add 'dark chocolate', 'cocoa' and 'choc ' to CAFFEINE, but not white chocolate, which has none. The line becomes "Caffeine: Dark Chocolate, Espresso, Matcha." Update `tests/test_caption.py` line 65 (it asserts the old string), then re-export. |
| 2 | MINOR | E100 | Caption / card 03 Pistachio | Allergen line | "pistachio (Pistachio)" never says "nuts". UK FSA's allergen is "nuts" (tree nuts), and a reader scanning for "nut" will not find it. The repeated word also reads like a glitch. | Render the nut group as "tree nuts: pistachio (Pistachio)" in `allergen_line()`. |
| 3 | MINOR | NEW | Caption tip 4 / card 06 Mango | Tips | The caption says "Use tinned mango: fresh mango, kiwi and pineapple stop gelatin setting." Card 06 says raw mango "can stop" it and offers a second way ("or simmer fresh purée first"), and its garnish is fresh mango cubes ("Fresh mango, mint"; "Dice the mango just before serving"). A cook can read the caption as "never use fresh mango", which clashes with the fresh cubes in the photo and the list. | "Use tinned mango purée in the cream (or simmer fresh purée first): raw mango, kiwi and pineapple stop gelatin setting." |
| 4 | MINOR | E102 | Caption | Hashtags | #dessertrecipes and #easydesserts are two generic dessert tags. E102's own pattern asks for "dish + recipe kind", and none is there. (Five tags, lower case, no repeats: the format is fine.) | Swap #dessertrecipes for #pannacottarecipe. |
| 5 | MINOR | E103 | 01_cover.png | Alt text | "Cover: 10 Panna Cotta Variations recipe cards, a vanilla panna cotta in salted caramel." It leaves out the cover's badges (Easy, 25 min + 6 h to set) and the garnish (caramel shard, flaky salt). The 25-minute working time is in no other text a screen reader reaches; the caption never states it. | "Cover: 10 Panna Cotta Variations, easy, 25 min + 6 h to set. Vanilla panna cotta in salted caramel." (99 characters). Or add the time to the caption intro. |
| 6 | MINOR | NEW | POSTING.md step 1 | Posting steps | It says what to do but not how. It does not say how the 12 PNGs get onto the phone. The phone's picker shows thumbnails, not file names, and downloaded files often list in reverse order. It does not say how to keep 3:4. A 4:5 crop cuts 90 px and clips the top header line and the @ handle on every slide. | "0. Save the 12 PNGs to the phone. 1. + -> Post -> select-multiple icon; tap the slides cover first ... closing last (the number on each thumbnail is its place); before Next, check the preview is 3:4, not cropped (tap the expand icon if it is)." |
| 7 | MINOR | E103 | POSTING.md step 3 / alt_text.txt | Alt text pasting | Every line in alt_text.txt starts with the file name ("01_cover.png: ..."). Step 3 says "paste each slide's line". Pasted whole, a screen reader reads out the file name, and the lines run to 94-112 characters (11 of 12 over 100), past the 100 the rule keeps to. | Say "paste the text after the colon", or put each file name on its own line above its alt text. |
| 8 | MINOR | E101 | POSTING.md step 4 | AI label | The step is there and in bold, but it does not say where the switch is. The app names it "Add AI label" on the last screen before Share; some versions put it under Advanced settings as "Label as made with AI". This is the one mandatory toggle. | "4. On the last screen before Share (or under Advanced settings), turn on Add AI label / Label as made with AI; check it is on before tapping Share." |

## Round 6 follow-up (reviews/pannacotta_2026-12-07_r6.md)
| R6 # | Round-6 item | Status | Evidence now |
|---|---|---|---|
| - | No findings in round 6 | - | Slide content hash unchanged (7e6d770b...935358cb) |
| gate note | Re-run pytest and precheck after the tool edits | FIXED | precheck.json checked_at 2026-12-07T23:29:54Z, after the edits; pytest 85 passed |
| D note | The caption must carry: milk, pistachio, soy in chocolate and coated beans, "contains gelatin, not vegetarian", the AI label | FIXED, except caffeine (#1) | All are in caption.txt / POSTING.md; caffeine misses Dark Chocolate (#1) |

## Section F in detail
- **Allergen line, checked line by line.** I checked all 96 list lines against ALLERGEN_RULES and by hand.
  - **Milk:** every card has cream; card 01 also has butter; cards 07 and 09 also have white chocolate. "every recipe" is right.
  - **Pistachio:** card 03 only (paste ×2, halved nuts).
  - **Soy:** 70% chocolate (02), choc coffee beans (04) and white chocolate (07, 09). "soy in most chocolate" is a fair hedge.
  - **Gelatin:** all 10 cards, so "not vegetarian" is right.
  - **Caffeine:** espresso (04) and matcha (07) are listed; dark chocolate (02) is missing (#1). Card 04's cocoa and coated
    beans add more, but that card is already listed.
  - **Absent, and correctly not listed:** no egg, gluten, sesame, peanut or alcohol on any card.
  - **Less obvious sources:**
    - Chocolate-coated coffee beans: soy, milk and caffeine, all already covered.
    - White chocolate: milk and soy, with no caffeine.
    - Butter: milk.
    - Coconut: not one of the UK FSA's 14 allergens, and the FDA dropped it from its tree-nut list in Jan 2025 (Q&A
      guidance, Edition 5), so leaving it off is right.
    - Desiccated coconut and bottled lemon or lime juice often carry sulphite preservative (most UK supermarket desiccated
      coconut does). In the finished dessert that is far below the 10 mg/kg labelling level (10 g of coconut in about
      1.2 kg), and "Check the labels of branded ingredients" covers it. Not a finding.
  - **Nothing extra.** The vanilla shard's pale flecks look like sesame (E66, accepted in round 6). The line rightly does
    not add sesame, because the recipe has none.
- **Tips against the cards.** I read every method and Quick Tips panel on slides 02-11.
  - Tip 1 (80-85 °C / 176-185 °F, never boil, gelatin off the heat) matches step 2 and step 3 on all 10 cards.
  - Tip 2 ("at least 6 hours, or overnight") matches step 4 and the cover's "+ 6 h to set".
  - Tip 3 (3-second hot-water dip, then flip) matches card 01's tip 1.
  - Tip 4: see #3.
- **Hook.**
  - "10 Panna Cotta Variations 🍮 One silky base, ten flavours, no oven needed." It is 73 characters with one emoji, and
    it names the dish.
  - "no oven" is true: the caramels are made on the hob.
  - "One silky base" describes the shared method; the intro's "Each recipe serves 6" makes clear each card is its own
    recipe. Acceptable.
- **No unbacked claims:** no banned word, and no health or diet labels.
- **Flavour list:** 1-10 Vanilla & Caramel ... Blueberry. It is identical in names and order to the cards' short names and
  the closing slide's labels.
- **Save, send and question:** "Save this for later, and send it to the friend who always brings dessert." and "Which one
  would you make first? Tell me in the comments 👇" are both present.
- **AI note:** "Photos are AI-generated." is in the caption, and POSTING step 4 holds the toggle.
- **Alt text.** I opened all 12 slides and cropped every photo at 2x.
  - Every line is 80-93 characters, names the dish and its flavour, and cards end "Recipe card."
  - What each photo shows matches its line:
    - 02: a caramel shard and flaky salt.
    - 03: 4 shards and a salt mound.
    - 04: halved, skin-on pistachios.
    - 05: 4 coated beans and cocoa dust (the alt says 4).
    - 06: a pile of pale shreds; "toasted coconut" is the honest intent, and the photo itself was accepted as E61 polish.
    - 07: 3-4 cubes and mint.
    - 08: matcha dust and one white chocolate plaque.
    - 09: 2 raspberries and mint.
    - 10: a seeded pulp dollop.
    - 11: about 7 berries and mint, with whole berries in the compote.
    - 12: a 2 x 5 grid of all 10.
  - Sauce colours match every line.
- **POSTING.md:**
  - It explains why the post is made by hand (the API allows 10 items at 4:5), then gives the order, caption, alt text, AI
    label ON, music rule, pinned question and record-keeping.
  - Albert could post with it. #6-#8 make it work for anyone.

## Process notes (not post findings; for the maintainers)
- **E100 tool gap (affects the next dish, not this one):** `allergens()` takes the first match per line, and the dairy
  keys come before the nut keys. Tested in memory:
  - "Peanut butter", "Walnut butter", "Almond milk" and "Pistachio cream" give milk only, and the nut is lost.
  - "Chocolate-hazelnut spread" gives soy only.
  - "Amaretti biscuits" gives gluten only; the almond and egg are lost.
  - Nothing detects alcohol: "Marsala wine" and "Rum" give nothing.
  - Collect every matching rule per line instead of the first, add alcohol keys, and add these as test cases. A tiramisu
    would need all of this.
- **E113:** `docs/CHECKLIST.md` section 5 gives a different hashtag scheme (dish, dish + recipe, dessert, home baking,
  brand tag) from `8_caption.md` (dish, dessert kind, method, cuisine). Make them agree.
- `assets/pannacotta/RETOUCH.json` and `SOURCES.md` were rewritten at 05:20 ET, after round 6. No photo file changed
  (latest 04:05:25 ET), so round 6's photo checks still hold.

## What I checked and found correct
- **A. Slide text vs content file:**
  - I opened all 12 slides and read every list, method and tip line against `content/pannacotta.json`: 96 ingredient
    lines, 50 steps and 30 tips are identical.
  - Nothing is clipped, overlapping or truncated.
  - Every card's number, title, tagline and photo belong together.
  - The cover has its count, title, Recipe Cards pill, badges, swipe cue and handle.
  - The closing slide shows all 10 flavours in order, with the save, share and follow lines and the handle.
- **B. Recipe completeness:**
  - Every list item is used or is the garnish, and each garnish in the photo is in its list.
  - Every card has 5 steps, the 80-85 °C heat with °F and "Do not boil", a 10-minute bloom, 6 h / overnight, and
    6 x 120 ml = Serves 6.
  - There are 3 tips per card, and none is repeated. No change since round 6.
- **C. Quantities:** precheck and validate show the same totals as round 6. I spot-checked 9 US conversions with
  `us_measures.us_measure` (cream 400 g, milk 200 g, sugar 70 g, coconut milk 100 g, mango 200 g, blueberries 150 g,
  matcha 5 g, passion fruit 120 g, espresso 60 g). All match the slides and are within 5%.
- **D. Food safety:** mango is tinned in the base and the coulis. Gelatin always goes in off the heat and is never
  boiled. The purées go in after 5 minutes' cooling. Every caramel is poured slowly, and card 04 warns that it spits.
  There is no raw egg and no alcohol. The caption tips repeat these safely.
- **E. Consistency and house rules:**
  - Same names on every card, UK spelling, and 10 different flavours, garnishes and taglines.
  - House photo style throughout; the cover is the whole dessert, with no spoon and no bite.
  - No props or text in any photo.
- **F. Caption pack:**
  - The format passes: length, hook, 5 lower-case hashtags, a generated flavour list matching the slides, the save/send
    line, the question and the AI note.
  - Alt text is present for all 12 slides, each at most 100 characters and true to its photo.
  - POSTING.md has the AI label step.
  - Open: caffeine (#1) and the seven polish items (#2-#8).
