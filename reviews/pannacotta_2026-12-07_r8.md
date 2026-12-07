# Independent review: pannacotta (2026-12-07, round 8: the caption pack fixes)
Verdict: PASS
Checked: 12 slides, 10 cards, 96 ingredient lines, 15 US conversions spot-checked
Findings: 0 BLOCKER, 0 MAJOR, 4 MINOR

Standout: round 7's MAJOR is fixed. The allergen line now reads "Caffeine: Dark Chocolate, Espresso, Matcha." I checked it
against all 96 list lines by hand and with the tool, one line at a time, and it is exact: nothing missing, nothing extra.
All 8 round-7 findings are dealt with (7 FIXED, 1 PARTLY). The 4 new findings are polish:
- three are in the generated POSTING.md: an unfilled `<dish>` placeholder, slide order told by file names the
  phone's picker does not show, and the "Advanced settings" label some app versions call "More options";
- one is a missing cocoa dusting in the Espresso alt text.

Gate state:
- `slides/pannacotta/precheck.json` says PASS (0 fails; 1 warning, card 02 gelatin 0.91%, accepted in the content file).
  checked_at 2026-12-07T23:39:20Z, after the last edits (caption JSON 18:38:29 ET, caption.py and tests 18:38:43 ET).
- `content_sha256` 7e6d770b...935358cb = `sha256sum content/pannacotta.json`. This is the same hash as rounds 6 and 7, so the
  slide content is unchanged.
- `caption_sha256` c0444ee9...6359800e59 = `sha256sum content/pannacotta_caption.json`.
- `caption.txt`, `alt_text.txt` and `POSTING.md` are byte-identical to what `tools/caption.py` builds now. I compared them
  in memory and wrote nothing.
- `python tools/caption.py check`: 0 FAIL, 0 WARN. Caption 1,242 characters, hook 73, 5 hashtags, 12 alt texts.
- `python tools/validate.py`: 0 FAIL, 1 WARN (the accepted one).
- `python -m pytest -q tests/`: 90 passed.
- `python tools/errors.py check`: exit 0.
- Photos: no file in `assets/pannacotta/` changed since round 6 (latest 04:05:25 ET), so I did not re-run
  `photo_check.py`, which writes files. I viewed the existing `speck_candidates.jpg`: 4 candidates, all cocoa-dust edges,
  rim highlights or a berry edge. None is a finding.

| # | Severity | Error id | Slide / card | Field | Problem | Suggested fix |
|---|---|---|---|---|---|---|
| 1 | MINOR | E109 | POSTING.md step 0 | Where the slides are | The step says "from the chat's file cards or Hugging Face recipe/posts/<dish>/". The `<dish>` placeholder is printed as it stands, and the step does not name the Hugging Face repo (README: `Greattests/qrl-exp0070-job`). Anyone but Albert, or Albert without the chat, cannot find the files from this line. The cause is `posting_md()` in `tools/caption.py`, line 200: the string is never filled. | Fill in the slug and name the repo: "Hugging Face `Greattests/qrl-exp0070-job`, folder `recipe/posts/pannacotta/`". Add `assert '<dish>' not in md` to `test_posting_steps_say_how`. |
| 2 | MINOR | E109 | POSTING.md steps 0-1 | Slide order | The order rests on file names ("go by the number at the start of each name"; "01_cover.png first ... (the number on each thumbnail is its place)"). Instagram's picker and most phone galleries show thumbnails only, with no names. The only numbers a poster sees are the ones printed on the slides. The cover shows a big "10", and each card shows its card number, one less than its file number (02_vanilla.png shows "01"). So "01 first" and "the number on each thumbnail" can be read as "the slide showing 01 first", which puts the Vanilla card before the cover. | "In the picker, go by what each slide shows: the cover ('10 Panna Cotta Variations', no recipe text) first, then the cards by the big number at the top, 01 to 10, then the 'Which one will you make first?' slide last. Instagram's counter on the picked thumbnails then reads 1 to 12." |
| 3 | MINOR | E109 | POSTING.md steps 3-4 | Menu name | Step 3 says "Advanced settings -> Accessibility -> Write alt text", and step 4 points to the same menu for the AI label. Some app versions label this menu "More options". Utah State University's Instagram accessibility guide says to tap "More options" at the bottom of the caption page, then "Write Alt Text"; Instagram's own help page says "Advanced Settings". A poster on a "More options" build finds neither step's menu. | "Advanced settings (called More options in some app versions) -> Accessibility -> Write alt text". Make the same change in step 4. |
| 4 | MINOR | E103 | 05_espresso.png | Alt text | "Espresso panna cotta in espresso caramel with 4 chocolate coffee beans. Recipe card." At 2x the photo also shows a cocoa dusting across the top, and the card lists it ("Choc coffee beans, cocoa"; tip 3 "a light dusting of cocoa"). The rule (8_caption.md; E103 prevent) asks for the garnish as the photo shows it. Every other card's alt line gives its whole garnish. | "Espresso panna cotta in espresso caramel with 4 chocolate coffee beans and cocoa. Recipe card." (94 characters) |

## Round 7 follow-up (reviews/pannacotta_2026-12-07_r7.md)
| R7 # | Round-7 item | Status | Evidence now |
|---|---|---|---|
| 1 | MAJOR: caffeine line leaves out Dark Chocolate | FIXED | caption.txt: "Caffeine: Dark Chocolate, Espresso, Matcha." `CAFFEINE` now holds 'cocoa', 'dark chocolate', 'milk chocolate' and 'choc ', and leaves out white chocolate. Per line: "Dark chocolate (70%)" and "Choc shards, sea salt" -> caffeine; "White chocolate" (07) and "White chocolate, chopped" (09) -> none. Tested in `test_allergen_line_is_built_from_the_cards` and `test_allergens_count_every_match_and_plant_milks`. |
| 2 | MINOR: "pistachio (Pistachio)" never says nuts | FIXED | Now "tree nuts - pistachio (Pistachio)", as suggested; the test asserts it. |
| 3 | MINOR: caption tip 4 drops the card's alternative | FIXED | Now "Use tinned mango purée in the cream (or simmer fresh purée first): raw mango, kiwi and pineapple can stop gelatin setting." It keeps card 06's "or simmer fresh purée first" and its "can stop". "in the cream" leaves the fresh mango cubes in the list and photo consistent. Catalogued as E108. |
| 4 | MINOR: two generic dessert hashtags | FIXED | #pannacotta #pannacottarecipe #easydesserts #nobakedessert #italiandessert. `check()` now warns when there is no dish + recipe-kind tag (WARNS test). |
| 5 | MINOR: cover alt leaves out the time badge | FIXED | "Cover: 10 Panna Cotta Variations, easy, 25 min + 6 h to set. Vanilla panna cotta in salted caramel." (99 characters). `check()` warns if the cover's time is missing. The shard and salt are still left out: accepted, because the 100-character limit leaves no room. |
| 6 | MINOR: POSTING step 1 says what, not how | PARTLY | Added: save to the gallery, the reverse-order warning, the select-multiple icon, the 3:4 preview check and why it matters. Still open: the order still rests on file names the picker does not show, and the path has an unfilled placeholder (new #1 and #2). E109 is catalogued with `test_posting_steps_say_how`. |
| 7 | MINOR: alt_text.txt lines start with the file name | FIXED | Each file name is on its own line, with its text on the next line. Step 3: "paste the text line under its file name ... (not the file name)". The pasted lines are 80-99 characters. Test `test_alt_text_file_puts_the_file_name_on_its_own_line`. |
| 8 | MINOR: AI label step does not say where the switch is | FIXED | Step 4: "On the last screen before Share (or under Advanced settings, depending on the app version) turn on the AI label ('Add AI label' / 'Label as made with AI'). Check it is on before you tap Share". See #3 for the menu's other name. |

Round 7 follow-up counts: 7 FIXED, 1 PARTLY, 0 NOT FIXED.

## Section F in detail
### Allergen line
I checked every one of the 96 list lines by hand and by running `allergens()` on each line alone.

Per allergen:
- **Milk:** cream on all 10 cards, plus:
  - butter on card 01;
  - white chocolate on cards 07 and 09.

  Coconut milk (card 05) is now correctly not dairy, but card 05 has heavy cream, so "every recipe" is right.
- **Tree nuts:** pistachio paste (×2) and halved pistachios on card 03 only.
  - Coconut is not a UK FSA allergen, and the FDA no longer counts it as a tree nut.
  - Mango is not a regulated allergen.
- **Soy in most chocolate:**
  - Dark Chocolate: 70% chocolate ×2 and the choc shards.
  - Espresso: the choc coffee beans.
  - Matcha: the white chocolate plaque.
  - Passion Fruit: the white chocolate base.

  This matches the line exactly: "Dark Chocolate, Espresso, Matcha, Passion Fruit".
- **Gelatin:** on all 10 cards, so "Contains gelatin, so not vegetarian." is right.
- **Caffeine:**
  - Dark Chocolate: 70% chocolate and the shards.
  - Espresso: espresso ×2, coated beans and cocoa.
  - Matcha: matcha ×2.

  White chocolate is correctly excluded. That gives exactly "Dark Chocolate, Espresso, Matcha".
- **Correctly absent:** egg, gluten, peanut, sesame and alcohol are on no card. The tool finds none of them.

Less obvious sources:
- Bottled lemon or lime juice can carry sulphites, and so can desiccated coconut.
  - The cards mean fresh juice, and the amounts are small.
  - "Check the labels of branded ingredients" covers it.
  - Not a finding.

### Tips against the cards
I read every Method and Quick Tips panel on slides 02-11.
- **Tip 1:** 80-85 °C / 176-185 °F, never boil, gelatin off the heat. Matches steps 2-3 on all 10 cards. Card 05 heats
  coconut milk with the cream, which the tip's wording covers.
- **Tip 2:** "at least 6 hours, or overnight". Matches step 4 everywhere and the cover's "+ 6 h to set".
- **Tip 3:** a 3-second hot-water dip, then flip. Matches card 01's tip 1. The moulds are lightly oiled on every card.
- **Tip 4:** matches card 06's tip 1 word for word in substance. It no longer contradicts the fresh-mango garnish.

### Hook and intro
- The hook names the dish in 73 characters with one emoji.
- "no oven" is true: caramels and toasting are done on the hob.
- "Each recipe serves 6" matches the cards (6 × 120 ml).

### Flavour list
It is generated, and identical in names and order to the cards' short names and the closing slide's labels.

### Save, send, question and AI note
- The save and send line is present.
- The question is present.
- "Photos are AI-generated." is present.
- POSTING step 4 has the toggle, in bold, with where to find it.

### Hashtags
5 tags, lower case, no repeats, and none in the body. They are dish, dish + recipe, dessert kind, method and cuisine,
which follows E102's pattern.

### No unbacked claims
No BANNED word, and no health or diet labels.

### Alt text
I opened all 12 slides and cropped every garnish at 2x.
- **Cover:** a vanilla panna cotta in caramel, with a shard and salt. The time badge is given; the garnish is left out
  for length, which is accepted.
- **02:** a shard and flaky salt.
- **03:** 4 shards and a salt mound.
- **04:** halved, skin-on pistachios.
- **05:** 4 coated beans and cocoa dust. The alt line leaves out the cocoa (#4).
- **06:** a pile of golden shreds, "toasted coconut".
- **07:** 3-4 cubes and mint.
- **08:** matcha dust and a white chocolate plaque.
- **09:** 2 raspberries and mint.
- **10:** a seeded pulp dollop.
- **11:** about 6-7 berries and mint, with whole berries in the compote.
- **12:** a 2 × 5 grid.

Sauce colours match every line. Every card line ends "Recipe card." All are 80-99 characters, and each sits on its own
line under its file name.

### POSTING.md
The steps would work for Albert as they stand. #1-#3 are about a person who does not have the chat, or who has a
different app build.

## Process notes (not post findings; for the maintainers)
### Allergen tool gaps
These affect future dishes, not this one. I ran `allergens()` in memory on edge cases.
- **Milk lost:**
  - "Goat's cheese" and "Goat's milk" lose their milk: 'oat' is in PLANT and matches inside "goat".
  - A combined garnish line loses its milk: "Whipped cream, toasted almonds" and "Cream, pistachios" give the nut only,
    because a nut word marks the line as a plant milk.
- **Not detected at all:**
  - crème fraîche / creme fraiche, ricotta, ghee, custard, kefir, dulce de leche;
  - meringue and lemon curd (egg);
  - marzipan, frangipane, praline and Nutella (nuts);
  - halva (sesame);
  - wafer (gluten);
  - Brazil nuts;
  - amaretti, which yields gluten only and loses the almond and egg.
- **Caffeine:** "Plain chocolate" (the UK name for dark), "Bittersweet chocolate", "Semisweet chocolate" and an unqualified
  "Chocolate chips" get soy but no caffeine.
- **Alcohol, false positives:** 'rum' fires on "crumbs" and "crumble" ("Digestive biscuit crumbs" -> alcohol), and
  "Brandy snaps" is flagged. The same `ALCOHOL` list drives `validate.py`'s "contains alcohol" warning on cards.
- **Alcohol, missed:** kirsch, Cointreau, cider, stout and Frangelico.
- **Cocoa butter:** "Cocoa butter" is flagged as milk.
- **Suggested fixes:**
  - Match on word boundaries.
  - Give the plant check exact phrases ("coconut milk", "almond milk", "oat milk"), not bare words.
  - Add the missing dairy, egg and nut foods, and the chocolate words.
  - Add these cases to `test_allergens_count_every_match_and_plant_milks`.

### Other notes
- The comment above `ALLERGEN_RULES` in `tools/caption.py` (line 33) still says "First match per line wins." The code
  now counts every match, so the comment should change.
- `skill/references/8_caption.md` line 18 still gives the hashtag scheme as "dish, dessert kind, method, cuisine".
  E102's prevent line, `docs/CHECKLIST.md` line 37 and the new WARN rule all ask for "dish + recipe kind" too. This is
  round 7's E113 note, half done.

## What I checked and found correct
- **A. Slide text vs content file:**
  - I opened all 12 slides. Every ingredient line (UK and US), step and tip on slides 02-11 matches
    `content/pannacotta.json`, whose hash has not changed since round 6.
  - Nothing is clipped, overlapping or truncated.
  - Card numbers, titles, taglines and photos belong together.
  - The cover has its count, title, Recipe Cards pill, Easy / 25 min + 6 h / 10 Recipes badges, swipe cue and handle.
  - The closing slide shows the 10 flavours in order, with the save, share and follow lines.
- **B. Recipe completeness:**
  - Every list item is used or is the garnish, and each garnish in a photo is in its list.
  - Every card has 5 steps, 80-85 °C with °F and "Do not boil", a 10-minute bloom, 6 h / overnight, and
    6 × 120 ml = Serves 6.
  - There are 3 distinct tips per card. No change since round 6.
- **C. Quantities:**
  - `validate.py` gives the same totals as round 7 (gelatin 0.91-1.30%, portions 121-130 g).
  - I spot-checked 15 US conversions with `us_measures.us_measure`, all different from round 7's nine. Each matches its
    slide, with the largest gap 6.4% (butter):
    - cream 90 g and 200 g;
    - butter 20 g;
    - sugar 100 g;
    - pistachio paste 70 g;
    - white chocolate 60 g;
    - raspberries 150 g;
    - desiccated coconut 10 g;
    - gelatin 9 g;
    - matcha 8 g;
    - coconut milk 400 g;
    - mango purée 150 g;
    - salt 2 g;
    - water 40 g;
    - milk 170 g.
- **D. Food safety:**
  - Mango is tinned in the base and the coulis, and the card and caption both give the simmer alternative.
  - Gelatin always goes in off the heat and is never boiled.
  - Purées go in after 5 minutes' cooling.
  - The caramel steps say to pour slowly, and card 04 warns that it spits.
  - There is no raw egg and no alcohol.
- **E. Consistency and house rules:**
  - The same ingredient names on every card, UK spelling, and 10 different flavours, garnishes and taglines.
  - House photo style throughout. The cover shows the whole dessert, with no spoon and no bite.
  - No props or text in any photo.
- **F. Caption pack:**
  - The allergen line is exact.
  - The tips agree with the cards.
  - The hook, intro, flavour list, save/send line, question, AI note and hashtags are correct.
  - Alt text is true to every photo, apart from the cocoa (#4).
  - POSTING.md has the AI label step and workable how-to steps; #1-#3 are polish.
