# Independent review: pannacotta (2026-12-07, round 10: confirmation after round 9's fixes)
Verdict: PASS
Checked: 12 slides, 10 cards, 96 ingredient lines, 55 US conversions spot-checked (every distinct gram line) + 3 in tips
Findings: 0 BLOCKER, 0 MAJOR, 1 MINOR

Standout: all 3 of round 9's findings are FIXED.
- alt_text.txt is now in pick order. All 12 "Pick N - ..." labels match what that picture shows (cover, card 01-10 by
  printed number and title, closing slide). Each text describes its own slide.
- POSTING.md step 1 lists all 10 printed titles in order. Step 3 pastes alt text in pick order. Step 0 is true: the
  Hugging Face folder holds the caption files.
- The allergen line is still exact, checked line by line against all 96 list lines.
- The Hugging Face folder `recipe/posts/pannacotta/` holds 17 files. All 17 are byte-identical to `slides/pannacotta/`.
- The slide PNGs are byte-identical to the 10:01 UTC upload that rounds 6-9 passed.
- One new MINOR (E109): step 1's new fallback, "tap it to see it full size", can mislead in the picker. The titles
  already make the order clear, so a poster still gets it right first time.

Gate state:
- `slides/pannacotta/precheck.json`: verdict PASS, 0 fails, 1 warning.
  - The warning is card 02's gelatin at 0.91%, accepted by its set_note.
  - checked_at 23:55:30 UTC (18:55:30 ET). That is after the last edits: validate.py 18:54:57 ET, caption.py 18:55:02 ET,
    tests 18:55:16 ET, slides re-rendered 18:55:27-29 ET.
- `content_sha256` 7e6d770b...935358cb = `sha256(content/pannacotta.json)`. Same as rounds 6-9.
- `caption_sha256` 51bd52b8...77485ab1 = `sha256(content/pannacotta_caption.json)`. Same as round 9: the caption JSON
  is unchanged, and only the generators changed.
- `caption.txt`, `alt_text.txt` and `POSTING.md` are byte-identical to what `tools/caption.py` builds now. I compared
  them in memory and wrote nothing.
- `python tools/caption.py check`: 0 FAIL, 0 WARN. Caption 1,242 characters, hook 73, 5 hashtags, 12 alt texts (80-99
  characters).
- `python tools/validate.py`: 0 FAIL, 1 WARN (the accepted one).
- `python -m pytest -q tests/`: 91 passed.
- `python tools/errors.py check`: exit 0 (101 errors, 77 findings classified; round 9's 3 are ingested).
- Hugging Face (read-only `list_repo_tree`, private dataset Greattests/qrl-exp0070-job):
  - The 12 PNGs and contact_sheet.jpg match local by LFS sha256 (last commit 10:01:27 UTC).
  - caption.txt, alt_text.txt, POSTING.md and precheck.json match local by git blob sha1 (committed 23:55:43 UTC, after
    the precheck). The folder's precheck.json now carries the caption hash.

| # | Severity | Error id | Slide / card | Field | Problem | Suggested fix |
|---|---|---|---|---|---|---|
| 1 | MINOR | E109 | POSTING.md step 1 | Slide order fallback | The new fallback "If a square thumbnail hides the number, tap it to see it full size" can mislead in Instagram's picker. (a) With select-multiple on, tapping a tile also selects it and gives it the next pick number. Checking a tile that is not next puts it out of order unless the poster taps it again to unselect, and the step does not say so. (b) The preview above the grid shows the current crop. If that is square (centre crop from row 180), the number (rows ~103-163) is still cut, so the tap may not show it. (c) Step 1 also names the closing slide by its heading "Which one will you make first?" (rows ~130-190), and a square tile cuts that heading too. What does show is the grid of 10 small desserts and "Save this post for later". I simulated the centre-square tiles at 300 px: all 10 printed titles are readable, and step 1 now lists them in order. A poster going by the titles gets the order right, hence MINOR. | Replace the fallback with: "Every title is different and shows in the thumbnail: go by the title. In the picker a tap also selects; tap a wrong pick again to unselect it." Describe the closing slide as 'the grid of 10 small panna cottas ("Save this post for later")'. Update the phrase that `test_posting_steps_say_how` asserts. |

## Round 9 follow-up (reviews/pannacotta_2026-12-07_r9.md)
| R9 # | Round-9 item | Status | Evidence now |
|---|---|---|---|
| 1 | MINOR E109: step 1 orders by a number that square thumbnails hide, and names only 2 of 10 titles | FIXED | Step 1 lists all 10 as printed, generated from `' '.join(r['title'])`: "01 Vanilla Bean & Salted Caramel; 02 Dark Chocolate Panna Cotta; ... 09 Passion Fruit & White Chocolate; 10 Blueberry Panna Cotta". I checked every title against slides 02-11; each matches its big number. In my square-tile simulation every title is legible. The added "tap it to see it full size" fallback is new #1. |
| 2 | MINOR E109, E103: step 3 matches alt text by file name, and file numbers are one higher than card numbers | FIXED | alt_text.txt reads "Pick N - <what it shows> (<file>)", then the text. Step 3: "paste "Pick 1" text into the 1st (the cover), "Pick 2" into the 2nd (card 01) ... "Pick 12" into the last (the closing slide). Paste only the text line under each "Pick" line". All 12 labels match the slides: Pick 2 = 02_vanilla.png showing "01 Vanilla Bean & Salted Caramel" ... Pick 11 = 11_blueberry.png showing "10 Blueberry Panna Cotta". Each text names that slide's flavour, sauce and visible garnish. `test_alt_text_file_puts_the_file_name_on_its_own_line` asserts the Pick 1, Pick 2 and Pick 12 lines. |
| 3 | MINOR E109: the Hugging Face folder lacks caption.txt and alt_text.txt, and the upload pattern excludes them | FIXED | `docs/WORKFLOW.md` step 9's `allow_patterns` now includes `'*.txt', '*.md'`. The folder holds caption.txt, alt_text.txt, POSTING.md and a current precheck.json, each byte-identical to local. Step 0 says "which also holds caption.txt, alt_text.txt and this file". Wording only (process): `skill/SKILL.md` line 97 still says "Upload the slides". |

Round 9 follow-up counts: 3 FIXED, 0 PARTLY, 0 NOT FIXED, 0 ACCEPTED.

## Section F in detail
### Allergen line (extended detectors)
I ran `allergens()` on each of the 96 list lines alone, then checked every result by hand.
- **Milk (every recipe):** heavy cream is on all 10 cards. Also whole milk (9 cards), butter (01) and white chocolate (07,
  09). Coconut milk (05, twice) correctly gives nothing, and card 05 keeps its cream.
- **Tree nuts, pistachio (Pistachio only):** pistachio paste twice and halved pistachios. Desiccated coconut and mango are
  correctly not counted as allergens.
- **Soy in most chocolate:**
  - Dark Chocolate: 70% chocolate twice, plus the choc shards.
  - Espresso: the choc coffee beans.
  - Matcha: the white chocolate.
  - Passion Fruit: the white chocolate.
  - The line names exactly these four.
- **Gelatin (all 10 cards):** "Contains gelatin, so not vegetarian." is right.
- **Caffeine:**
  - Dark Chocolate: the chocolate and the shards.
  - Espresso: espresso twice, plus the beans and cocoa.
  - Matcha: matcha twice.
  - White chocolate (07, 09) is correctly excluded, so the list is exactly "Dark Chocolate, Espresso, Matcha".
- **Correctly absent:**
  - No alcohol: `has_alcohol` is false on every line, and none is meant.
  - No egg, gluten, peanut or sesame on any card.
  - Sugar, water, salt, vanilla bean, lime zest and juice, lemon juice, fruit and mint give nothing.
- The line is exact: nothing missing, nothing extra. It is identical to round 9's.

### Caption, alt text, POSTING.md (full pass)
- **caption.txt:** hook, intro, flavours, tips, save line, question, allergen line, AI note and hashtags are unchanged
  since round 9 and still right.
  - The flavour list equals the closing slide's labels in order.
  - The tips agree with the cards: 80-85 °C / 176-185 °F, never boil, gelatin off the heat; 6 h or overnight; a 3-second
    dip; tinned mango or simmered fresh purée.
  - "Each recipe serves 6" matches every card.
- **alt_text.txt:** 12 pick blocks, each label in the order the poster picks.
  - Garnish counts at 2x: card 02 has 4 chocolate triangles ("4 on each"), card 04 has 4 chocolate coffee beans plus
    cocoa ("4 choc coffee beans").
  - Mango cubes with mint, 2 raspberries with mint, blueberries with mint, a white chocolate piece on matcha dust, and
    passion fruit pulp on top: all match their texts.
  - The cover text has the 25 min + 6 h time; the closing text matches the slide.
- **POSTING.md:**
  - Step 0: the folder exists and holds everything named. The dataset is private, so this works for Albert's login; the
    chat's file cards are the first option.
  - Step 1: all 10 titles in order. The 3:4 check is kept. Only new #1.
  - Step 2: paste the whole caption.
  - Step 3: pick order, and only the text lines.
  - Step 4: the AI label is in bold.
  - Steps 5-7 are unchanged.

## Process notes (not post findings; for the maintainers; future dishes only)
- **Fixed since round 9:**
  - cornflour, rice flour, cornstarch, cream of tartar and butterfly pea no longer give false allergens;
  - praline, wafer, shortbread, graham crackers and rolled oats now count;
  - liqueurs, wines, Kahlúa and Bailey's are now flagged as alcohol;
  - brandy snaps are no longer flagged as alcohol;
  - the E109 prevent line now says "the numbers and titles printed on the slides".
- **Still open in `caption.py`:**
  - "Creamed coconut" and "Coconut condensed milk" still give milk.
  - "Amaretti biscuits" gives gluten only. Amaretti are almond and egg white, often gluten-free.
  - "Peanut butter cups" give peanuts only, losing their chocolate's milk and soy.
  - "Brandy snaps", "Oreo", "Brownie" and "Pretzels" give no allergen at all.
  - "Chocolate brownie" gives soy only.
  - "Praline" prints as "tree nuts - praline" without naming the nut.
  - Suggest adding these to `test_allergens_count_every_match_and_plant_milks`.
- `skill/SKILL.md` line 97 says "Upload the slides". It could say "slides and caption pack", to match WORKFLOW.md.
- `speck_candidates.jpg` is not in the Hugging Face folder even though `*.jpg` is in the pattern. This is harmless,
  because it is a review file, not part of the posting pack.

## What I checked and found correct
- **A. Slide text vs content file:**
  - I opened all 12 slides. The content hash is unchanged since round 6, and the PNGs are byte-identical to the passed
    upload.
  - Every list line (UK and US), step and tip on slides 02-11 is legible, with nothing clipped or overlapping.
  - Card numbers, titles, taglines and photos belong together.
  - The cover has the count, title, Recipe Cards pill, Easy / 25 min + 6 h to set / 10 Recipes badges, swipe cue and
    handle.
  - The closing slide shows the 10 flavours in card order, with the save, share and follow lines.
- **B. Recipe completeness:**
  - Every list item is used in the method or is the garnish, and every garnish in a photo is listed or covered by a tip
    (matcha dusting, caramel shard, passion fruit on top).
  - Each card has 5 steps, with 80-85 °C (176-185 °F) and "Do not boil", a 10-minute bloom, and "6 hours or overnight".
  - 6 × 120 ml = Serves 6 on every card, and each card has 3 distinct tips.
- **C. Quantities:**
  - `validate.py`: gelatin 0.91-1.30% (card 02's set_note covers the low value), portions 121-130 g.
  - I recomputed all 55 distinct gram lines with `us_measures.us_measure`. All equal the slide text, and the largest
    gap is 6.7% (lemon / lime juice 10 g = 2 tsp).
  - Tip grams checked by hand: espresso 120 g = ½ cup; raspberries 220 g ≈ 1¾ cups; blueberries 200 g = 1¼ cups (about
    7% under, within 8%).
- **D. Food safety:**
  - Mango is tinned in the base and the coulis, with the simmer alternative on the card and in the caption.
  - Gelatin always goes in off the heat and is never boiled.
  - Purées go in after 5 minutes' cooling.
  - The caramel steps say to pour or whisk slowly, and card 04 warns that it spits.
  - There is no raw egg and no alcohol.
- **E. Consistency and house rules:**
  - Same ingredient names on every card, UK spelling, and 10 different flavours, garnishes and taglines.
  - House photo style throughout: cream seamless background, gold-rim coupe and smooth dome.
  - The cover shows the whole dessert, with no spoon and no bite.
  - No props or text in any photo.
- **F. Caption pack:**
  - The allergen line is exact (all 96 lines) and the tips agree with the cards.
  - The hook names the dish (73 characters).
  - There are 5 specific lower-case hashtags, and the flavour list is generated.
  - There are no unbacked claims, and the AI note and the AI label step are present.
  - The alt text is in pick order and true to every photo.
  - POSTING.md works for a person posting by hand; #1 is polish on the fallback only.
