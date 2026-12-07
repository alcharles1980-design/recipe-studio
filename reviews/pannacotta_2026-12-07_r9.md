# Independent review: pannacotta (2026-12-07, round 9: confirmation after round 8's fixes)
Verdict: PASS
Checked: 12 slides, 10 cards, 96 ingredient lines, 12 US conversions spot-checked
Findings: 0 BLOCKER, 0 MAJOR, 3 MINOR

Standout: all 4 of round 8's findings are FIXED.
- The allergen line is still exact. I checked it against all 96 list lines, one line at a time.
- The Hugging Face folder that step 0 now names exists. Its 12 PNGs are byte-identical (sha256) to `slides/pannacotta/`.
- The 3 new findings are polish in the posting steps, all E109:
  - #1: the card numbers that step 1 orders by sit above a square thumbnail.
  - #2: step 3 still matches alt text by file name, and the file numbers are one higher than the card numbers.
  - #3: the Hugging Face folder has no caption.txt or alt_text.txt.
- Nothing in the slides, the recipes or the caption text is wrong.

Gate state:
- `slides/pannacotta/precheck.json`: PASS, 0 fails, 1 warning. The warning is card 02's gelatin at 0.91%, accepted in the
  content file.
  - checked_at 2026-12-07T23:48:07Z (18:48:07 ET). That is after the last edits: validate.py at 18:47:08 ET; caption.py,
    the caption JSON and the tests at 18:47:27 ET.
- `content_sha256` 7e6d770b...935358cb equals `sha256sum content/pannacotta.json`. This is the same hash as rounds 6-8.
- `caption_sha256` 51bd52b8...77485ab1 equals `sha256sum content/pannacotta_caption.json`.
- `caption.txt`, `alt_text.txt` and `POSTING.md` are byte-identical to what `tools/caption.py` builds now. I compared them
  in memory and wrote nothing.
- `python tools/caption.py check`: 0 FAIL, 0 WARN. Caption 1,242 characters, hook 73, 5 hashtags, 12 alt texts.
- `python tools/validate.py`: 0 FAIL, 1 WARN (the accepted one).
- `python -m pytest -q tests/`: 91 passed.
- `python tools/errors.py check`: exit 0 (101 errors, 74 findings classified).
- Photos: `assets/pannacotta/` is unchanged since 05:20 ET, before round 6.
  - The 12 slide PNGs equal the Hugging Face copies uploaded at 10:01 UTC, so the slides are the ones rounds 6-8 passed.
  - I did not re-run `photo_check.py`, because it writes files.
  - The existing `speck_candidates.jpg` shows 4 candidates: cocoa-dust edges, rim highlights and a berry edge. None is a finding.

| # | Severity | Error id | Slide / card | Field | Problem | Suggested fix |
|---|---|---|---|---|---|---|
| 1 | MINOR | E109 | POSTING.md step 1 | Slide order | Step 1 orders the cards "by the big number printed on each". On every card that number sits in rows 103-163 of 1440. A centre-square thumbnail spans rows 180-1260, so a square picker or gallery tile does not show the number (the cover's "10", rows 122-211, is partly cut). The title stays visible. I simulated the crop: card 01's tile shows "Vanilla Bean & Salted Caramel" but no "01". The step names only the first and last cards. It uses the closing grid's short names ("01 Vanilla & Caramel"), not the printed title "Vanilla Bean & Salted Caramel". If the tiles are square, the poster has only the titles to go by and gets 2 of the 10. | Generate all 10 printed titles in order: "01 Vanilla Bean & Salted Caramel, 02 Dark Chocolate, 03 Pistachio, 04 Espresso, 05 Coconut & Lime, 06 Mango, 07 Matcha, 08 Raspberry, 09 Passion Fruit & White Chocolate, 10 Blueberry". Use `' '.join(r['title'])`. Add: "if a tile hides the number, tap it to see it full size at the top". |
| 2 | MINOR | E109, E103 | POSTING.md step 3 / alt_text.txt | Alt text mapping | Step 1 now says, rightly, that the picker shows pictures, not file names. Step 3 still says to paste "the text line under its file name", and the Write alt text screen also shows only pictures. The file numbers are one higher than the printed card numbers: `02_vanilla.png` is card 01, and `11_blueberry.png` is card 10. A poster who matches numbers puts the Vanilla text on the card showing "02" (Dark Chocolate), and every card after it is off by one. Screen-reader users would then hear the wrong flavour. Pasting in file order is correct, because alt_text.txt is in pick order, but the step does not say so. Each text names its flavour, so a careful poster can catch it; hence MINOR. | Step 3: "The alt text screen lists your 12 picks in the order you chose them. alt_text.txt is in the same order: the 1st text goes on the cover, the 2nd on card 01, and so on to the 12th on the closing slide." Optionally put the visible label after each file name in alt_text.txt, e.g. "02_vanilla.png (card 01, Vanilla Bean & Salted Caramel)". |
| 3 | MINOR | E109 | POSTING.md step 0 | Where the files are | Step 0 names the Hugging Face folder `recipe/posts/pannacotta/` as the place to get the slides. I listed it read-only: it holds the 12 PNGs, `contact_sheet.jpg` and a `precheck.json` from 10:23 UTC that has no caption hash. It has no `caption.txt`, `alt_text.txt` or `POSTING.md`, and steps 2-3 need the first two. The upload in `docs/WORKFLOW.md` step 9 uses `allow_patterns=['*.png', '*.json', '*.jpg']`, so even the post-review upload will never put them there. Anyone posting from Hugging Face without the chat (the case round 8 #1 was about) gets the slides but not the caption or the alt text. | Add `'*.txt', '*.md'` to `allow_patterns` in WORKFLOW.md step 9 (and say "slides and caption pack" in SKILL.md's upload line). Re-upload after this round so the folder's precheck.json is current. Step 0 can then add: "caption.txt and alt_text.txt are in the same folder". |

## Round 8 follow-up (reviews/pannacotta_2026-12-07_r8.md)
| R8 # | Round-8 item | Status | Evidence now |
|---|---|---|---|
| 1 | MINOR: POSTING step 0 has a `<dish>` placeholder and no repo name | FIXED | Now reads "the Hugging Face dataset Greattests/qrl-exp0070-job, folder recipe/posts/pannacotta/". I listed that folder read-only (`list_repo_tree`, `repo_type='dataset'`): all 12 PNGs are there, each with an LFS sha256 equal to the local file's. `test_posting_steps_say_how` asserts the repo name and `'<dish>' not in md`. What the folder lacks is new #3. |
| 2 | MINOR: slide order rests on file names the picker does not show | FIXED | Step 1 now goes "by what each one shows". I checked every name it gives against the slide images. The cover has the big "10" and "PANNA COTTA". The cards show 01-10 as the big number at the top (02_vanilla.png shows "01"; 11_blueberry.png shows "10"). The closing slide's heading is exactly "Which one will you make first?". "Instagram numbers your picks 1-12" is right. What remains: square thumbnails can hide the number (new #1), and step 3 still matches alt text by file name (new #2). |
| 3 | MINOR: the "Advanced settings" menu is "More options" in some app versions | FIXED | Step 3: 'Advanced settings (called "More options" in some app versions) -> Accessibility -> Write alt text'. Step 4: "under Advanced settings / More options". The test asserts 'More options'. |
| 4 | MINOR: Espresso alt text leaves out the cocoa | FIXED | Now "Espresso panna cotta in espresso caramel with 4 chocolate coffee beans and cocoa. Recipe card." That is 94 characters (limit 100). In my 3x crop of 05_espresso.png there are exactly 4 glossy chocolate-coated beans and a cocoa dusting across the top and on the beans. This matches the list line "Choc coffee beans, cocoa" and tip 3. |

Round 8 follow-up counts: 4 FIXED, 0 PARTLY, 0 NOT FIXED.

Round 8's process notes:
- Fixed:
  - the `ALLERGEN_RULES` comment ("EVERY matching rule counts");
  - the hashtag scheme in `8_caption.md` line 18, which now includes "dish + recipe kind";
  - Goat's milk / cheese;
  - "Whipped cream, toasted almonds";
  - crème fraîche, ricotta, ghee, custard, kefir, meringue, lemon curd, marzipan, frangipane, Nutella, halva, Brazil nut;
  - bittersweet chocolate's caffeine;
  - kirsch, Cointreau, cider, stout, Frangelico;
  - cocoa butter, and "crumbs" no longer read as rum.
- Still open: see the process notes below.

## Section F in detail
### Allergen line (the hardened detector)
I ran `allergens()` on each of the 96 list lines alone, then checked every result by hand.
- **Milk:** cream on all 10 cards.
  - Also whole milk, butter (01) and white chocolate (07 and 09).
  - Coconut milk (05, twice) gives nothing, which is right, and card 05 still has cream. So "every recipe" is right.
- **Tree nuts:** pistachio paste (twice) and halved pistachios on card 03 only, so "tree nuts - pistachio (Pistachio)".
  - Desiccated coconut and mango are not regulated allergens.
- **Soy in most chocolate:**
  - Dark Chocolate: 70% chocolate twice, plus the shards.
  - Espresso: the choc coffee beans.
  - Matcha: the white chocolate.
  - Passion Fruit: the white chocolate.
  - The line names exactly these four.
- **Gelatin:** on all 10 cards, so "Contains gelatin, so not vegetarian." is right.
- **Caffeine:**
  - Dark Chocolate: the chocolate and the shards.
  - Espresso: espresso twice, plus the beans and cocoa.
  - Matcha: matcha twice.
  - White chocolate (07, 09) is correctly excluded. That gives exactly "Dark Chocolate, Espresso, Matcha".
- **Correctly absent:**
  - The whole-word `ALCOHOL_RE` finds no alcohol, and none is meant.
  - No card has egg, gluten, peanut or sesame.
  - Sugar, water, salt, vanilla, lime zest or juice, lemon juice and the fruit lines give nothing.

The line is exact: nothing missing, nothing extra. It is identical to round 8's.

### Caption, alt text, POSTING.md (full pass)
- **Hook, intro, flavours, tips, save line, question, AI note, hashtags:** unchanged since round 8 and still right.
  - The flavour list equals the closing slide's labels in order.
  - The tips agree with the cards: 80-85 °C / 176-185 °F, never boil, gelatin off the heat; 6 h or overnight; a
    3-second dip; tinned mango or simmered fresh purée.
- **Alt text:** I checked all 12 lines again against the slides (80-99 characters each).
  - Each card line names its flavour, sauce and visible garnish, and ends "Recipe card.".
  - The cover line has the time badge.
  - The closing line matches the slide.
- **POSTING.md:**
  - The AI label step is present, in bold.
  - The 3:4 check is right: a 4:5 centre crop removes 45 px top and bottom, which cuts the handle at rows ~1395-1410 and
    clips the header line.
  - Steps 4-7 are unchanged.
  - The only new issues are #1-#3.

## Process notes (not post findings; for the maintainers)
I checked the hardened detectors in memory on edge cases. These affect future dishes only.
- **`caption.py` false positives.** `ALLERGEN_RULES` still matches substrings:
  - "Cornflour", "Rice flour" and "Almond flour" give gluten. Cornflour is a common dessert thickener, so this one matters.
  - "Cream of tartar" and "Butterfly pea flower" give milk.
  - "Creamed coconut" and "Coconut condensed milk" keep milk, because the plant word comes after the dairy word or is not
    next to it.
- **`caption.py` misses:**
  - no allergen at all for praline, wafer, shortbread, graham crackers and rolled oats (the UK lists oats with the
    gluten cereals);
  - "Amaretti biscuits" gives gluten only, with no almond or egg;
  - "Peanut butter cups" loses the milk and soy of their chocolate.
- **`validate.py` `ALCOHOL_RE` (whole words):**
  - plurals and other spellings are missed: "liqueurs", "wines", "Kahlúa", "Bailey's";
  - "Brandy snaps" is still flagged, though most contain no brandy.
- **Suggested fixes:** add word boundaries and plural forms; add a not-gluten list (cornflour, cornstarch, rice flour,
  ground almonds); add the misses above to `test_allergens_count_every_match_and_plant_milks`.
- `skill/errors.yaml` E109's prevent line still says "order by number". If #1 is taken up, it should say "by the printed
  number and title".

## What I checked and found correct
- **A. Slide text vs content file:**
  - I opened all 12 slides.
  - The content hash is unchanged since round 6, and the slide PNGs are byte-identical to the 10:01 UTC upload.
  - Every list line (UK and US), step and tip on slides 02-11 is legible, with nothing clipped or overlapping.
  - Card numbers, titles, taglines and photos belong together.
  - The cover has the count, title, Recipe Cards pill, Easy / 25 min + 6 h to set / 10 Recipes badges, swipe cue and handle.
  - The closing slide shows the 10 flavours in card order, with the save, share and follow lines.
- **B. Recipe completeness:**
  - Every list item is used in the method or is the garnish, and every garnish in a photo is listed.
  - Each card has 5 steps, with 80-85 °C (176-185 °F) and "Do not boil".
  - Each card has a 10-minute bloom, "6 hours or overnight", and 6 × 120 ml = Serves 6.
  - There are 3 distinct tips per card.
- **C. Quantities:**
  - `validate.py` totals are as in round 8 (gelatin 0.91-1.30%, portions 121-130 g).
  - I spot-checked 12 US conversions with `us_measures.us_measure`, and all equal the slides; the largest gap is 6.7%
    (lemon juice 10 g = 2 tsp). The 12: cream 350 g and 400 g; milk 200 g; sugar 75 g; espresso 60 g; matcha 5 g;
    passion fruit pulp 120 g; mango purée 200 g; blueberries 150 g; lemon juice 10 g; water 50 g; dark chocolate 100 g.
- **D. Food safety:**
  - Mango is tinned in the base and the coulis, with the simmer alternative on the card and in the caption.
  - Gelatin always goes in off the heat and is never boiled.
  - Purées go in after 5 minutes' cooling.
  - The caramel steps say to pour slowly, and card 04 warns that it spits.
  - There is no raw egg and no alcohol.
- **E. Consistency and house rules:**
  - Same ingredient names on every card, UK spelling, and 10 different flavours, garnishes and taglines.
  - House photo style throughout: cream seamless background, gold-rim coupe and smooth dome.
  - The cover shows the whole dessert, with no spoon and no bite.
  - No props or text in any photo.
- **F. Caption pack:**
  - The allergen line is exact (all 96 lines).
  - The tips agree with the cards.
  - The hook names the dish (73 characters).
  - There are 5 specific lower-case hashtags, and the flavour list is generated.
  - There are no unbacked claims, and the AI note is present.
  - The alt text is true to every photo, the Espresso cocoa included.
  - POSTING.md's steps work for Albert as written; #1-#3 make them robust for anyone else.
