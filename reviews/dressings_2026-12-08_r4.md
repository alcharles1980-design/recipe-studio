# Independent review: dressings (2026-12-08, round 4 - confirmation)
Verdict: PASS
Checked: 17 slides, 15 cards, 125 ingredient lines, 75 US conversions spot-checked (every gram line)

precheck.json: PASS, checked_at 2026-12-09T00:20:47Z. Its content_sha256 (92572d94…f442d) equals the sha256 of
content/dressings.json, and its caption_sha256 (c3275e0a…9f2c) equals the sha256 of content/dressings_caption.json
(unchanged since round 3). Only warning: E102, accepted in the content file. All 17 slides were re-rendered at 19:20 after
the edits; the photos in assets/dressings/ are unchanged since before round 3 (15 card photos 18:57, cover 19:02).
Per the brief for this round I did not run precheck.py, render.py or photo_check.py (they rewrite files); I read the
existing speck_candidates.jpg (photos unchanged).

| # | Severity | Error id | Slide / card | Field | Problem | Suggested fix |
|---|---|---|---|---|---|---|
| 1 | MINOR | E174 | 07 / card 06 Blue Cheese; 14 / card 13 Raspberry | tip 3 | The new Blue Cheese tip 3 "Crumble the cheese with your fingers, not a knife, so it stays chunky." is now almost the same tip as Raspberry tip 3 "Crumble the goat's cheese with your fingers into small pieces." Brief B9: tips not repeated across cards. Within card 06 it is fine (it fits the "chunky" tagline and the kept crumbs of steps 2 and 4). | Change one of them, e.g. card 06: "Keep a few of the biggest crumbs back for the top: they show it is homemade." or a storage tip; or card 13: "Chill the goat's cheese first so it crumbles cleanly." |
| 2 | MINOR | E95, E181 | 04 / card 03 Honey Mustard (with 03 / card 02, 08 / card 07) | tagline | "Sweet, creamy and tangy, with a little crunch." fixes the "mustardy" repeat with card 01, but three taglines now pair sweet + tangy: 02 "Dark, sweet and tangy", 03 "Sweet, creamy and tangy", 07 "Pink, tangy and sweet". The "crunch" comes from the apple and little gem, not the dressing (wholegrain mustard seeds pop rather than crunch), so it describes the salad. Readable and true of the plate; polish only. | Optional: "Sweet, creamy and mustard-seed speckled." or "Honey-sweet and creamy, with crisp apple." |

## Changes since round 3 (each checked on the slide and in the file)
| Change | Status | Evidence |
|---|---|---|
| 15 Avocado Lime "Tinned sweetcorn, drained" | CORRECT | 16_avocadolime.png To serve line 2 reads "Tinned sweetcorn, drained", not clipped. Step 4 "sweetcorn (corn)" still matches; alt text "romaine, sweetcorn and tomatoes" agrees; photo shows corn kernels. |
| 10 Tahini Lemon "Tinned chickpeas, drained" | CORRECT | 11_tahini.png To serve line 2 reads "Tinned chickpeas, drained", fits the column; step 4 "add chickpeas" matches; 2 chickpeas in the photo. |
| Cover sub-line "Shake, whisk or blend" | CORRECT | 01_cover.png badge 1 reads "EASY / Shake, whisk or blend" in one line, no overlap with the divider; covers the jar (01, 02, 03, 09, 11, 14), whisk/stir (04-07, 10, 12) and blender (08, 13, 15) cards. |
| 06 Blue Cheese tip 3 | CORRECT on its card (see #1 for a cross-card repeat) | 07_bluecheese.png tip 3 "Crumble the cheese with your fingers, not a knife, so it stays chunky." on one line, not clipped; no longer repeats the tagline (round 3 #3). |
| 03 Honey Mustard tagline | CORRECT (see #2, polish) | 04_honeymustard.png tagline "Sweet, creamy and tangy, with a little crunch." on one line; no longer shares "mustardy" with card 01. |

## Earlier accepted photo polish: still a fair call?
Yes, all of it. The photos are byte-for-byte the same files as in round 3 (timestamps before round 3), and none of the
points is wrong or unsafe: shallot slivers on 01 read as chopped shallot (it is in the dressing); Caesar's herb-like
streaks read as pepper/anchovy flecks; little gem drawn frilly on 03 and 08 is a style call; the balsamic reading as
glaze on 02 matches "thick and glossy" and tip 2 about thick aged balsamic; the repeated leaf types (iceberg 05/06/07,
rocket 02/09, spinach 12/13, romaine 04/15) come from the classic pairings and each card's full salad differs; the dots on
15 are herb/pepper flecks in an avocado dressing; fennel looking like leek at 2x on 09 is named in the list and alt text.

## Follow-up of round 3 (reviews/dressings_2026-12-08_r3.md)
| r3 # | Status | Evidence |
|---|---|---|
| 1 tinned corn / chickpeas (E188) | FIXED | Card 15 "Tinned sweetcorn, drained"; card 10 "Tinned chickpeas, drained" on the slides and in content/dressings.json. |
| 2 cover "Shake or whisk" | FIXED | Cover badge now "Shake, whisk or blend". |
| 3 Blue Cheese tip 3 repeats tagline; "mustardy" twice | FIXED | Tip 3 is now a crumbling tip (different point from the tagline); 03 tagline no longer says "mustardy". New minor side effects logged as #1 and #2. |

Follow-up counts: FIXED 3, PARTLY 0, NOT FIXED 0, ACCEPTED 0 new (earlier photo polish still ACCEPTED).

## What I checked and found correct
- A (slide text vs content): all 17 slides read line by line against content/dressings.json; every ingredient line, UK/US amount, step and tip matches; nothing clipped, overlapping or truncated (longest lines: card 09 tip 3, card 11 tip 2, card 05 tip 1 all fit the tips panel). Number, title, tagline and photo belong together on every card. Cover: 15, Salad Dressings, Made Easy, Recipe Cards, Easy / 5–35 min / 15 Recipes, swipe cue, handle. Closing: 15 names in card order, matching the caption list; save / share / follow lines; handle.
- B (completeness): every base ingredient used in its method and every method item listed; 5 ordered steps per card; every wait timed (rest 5 min, chill 30 min, rub 1 min, blend 30 s / 1 min); photos match their To serve lists (unchanged from round 3).
- C (quantities): all 75 gram lines recomputed with tools/us_measures.py: every US amount equals the tool's output, largest deviation 6.7% (lemon / lime juice, honey 15 g); amounts inside steps and tips (60 ml milk, 60 ml lemon juice) carry US measures.
- D (safety): no raw egg (shop-bought mayonnaise, Caesar tip explains); frozen edamame and raspberries cooked and cooled; corn and chickpeas now tinned; storage times as round 3; no alcohol, gelatin or enzyme issue.
- E (consistency): no repeated flavour; 15 different taglines (sweet/tangy overlap noted as polish); UK spelling; same ingredient names across cards; house style holds (ivory background, gold-rim plate, glass jug); no spoons, hands or text in photos; cover raspberry salad whole and untouched.
- F (caption pack): caption file unchanged (sha matches); hook, four tips, flavour list, allergen line (milk, egg, gluten, fish, mustard, sesame, soy, rennet, honey, sulphites, miso barley note), 5 lower-case hashtags (E102 accepted), 17 alt-text lines and POSTING.md all still agree with the cards after this round's edits.
