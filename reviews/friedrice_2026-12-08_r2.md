# Independent review: friedrice (2026-12-08, round 2)
Verdict: FAIL
Checked: 13 slides, 11 cards, 91 ingredient lines, 10 US conversions spot-checked

Precheck: `slides/friedrice/precheck.json` verdict PASS, no fails, no warnings; content_sha256 b4e0d815...bfadfe88cdb5d
equals the sha256 of `content/friedrice.json`. `python -m pytest -q tests/`: 153 passed. `tools/photo_check.py post`:
1 candidate (card 04, 933,585), a shadow between rice grains, not a speck. Garnish crops at 2x: card 03 has 3 prawns
(one tail visible, accepted); card 05 has 3 cashews and 2 coriander sprigs; card 10 has 2 dried chillies and a heap of
peppercorns (accepted, D62); card 06 has 2 chilli rings and crispy basil; card 07 has 1 fried egg with crispy shallots.

| # | Severity | Error id | Slide / card | Field | Problem | Suggested fix |
|---|---|---|---|---|---|---|
| 1 | MAJOR | E191 | caption tip 3 | leftovers line | The new line says to serve straight away, chill leftovers within 1 hour and not reheat them again, but it never says how long the leftovers keep. Rule 4.3 asks for all three parts: chill within an hour, eat within a day, reheat once. Food Standards Scotland says to eat cooked rice within 24 hours. A reader could keep leftover fried rice in the fridge for days and eat it cold. | "...so chill any leftovers within 1 hour, eat them cold within 24 hours and don't reheat them again." |
| 2 | MINOR | E161 | 12 / card 11 Veg & Tofu | method steps 1-4 | It is the only card that never gives a heat level or names the wok. The tofu fries "8 minutes, until golden" (it has a cue), but the rice stages give times only. The caption's "Once the rice goes in, keep the heat high" is the only place that says so. | Step 1: "...fry in half the vegetable oil in a wok over a medium-high heat 8 minutes...". Step 2 or 3: "Turn the heat to high". |
| 3 | MINOR | E161 | 07 / card 06 Thai Basil | method step 1 | "Fry the basil leaves in the vegetable oil 20 seconds until crisp" never says to heat the oil first. Leaves put into cold oil will not crisp in 20 seconds. | "Heat the vegetable oil in a wok until it shimmers; fry the basil 20 seconds until crisp..." |
| 4 | MINOR | NEW | 07 / card 06 Thai Basil | method step 2 | 3 crushed garlic cloves go in with the raw chicken over a high heat for the full 5 minutes. Crushed garlic scorches and turns bitter in that time. Card 09's own tip warns that dark garlic tastes bitter. | "Stir-fry the chicken over a high heat 4 minutes; add the garlic for the last minute, until no pink is left", or add the garlic in step 3. |
| 5 | MINOR | E12 | 08 / card 07 Nasi Goreng | method step 5 | "...top the domes with them and the shallots" uses the same words step 2 used for the chopped shallots, which are already cooked into the rice. The topping is the separate line "Crispy fried shallots". | "...top the domes with them and the crispy shallots." |
| 6 | MINOR | NEW | 08 / card 07 Nasi Goreng | tip 3 vs step 5 | The tip says to cook the yolk firm with any eggs other than British Lion, but the only egg step (3 minutes, whites fully set) gives no time or cue for a firm yolk. Readers outside the UK cannot buy Lion eggs, so this is how they cook it. | Tip: "...with any other eggs, cover the pan and fry 2 minutes more, until the yolk is firm." (or a basting cue) |
| 7 | MINOR | E13 | 04 / card 03 Special | ingredient line | The line now reads "Raw king prawns (shrimp)" with no preparation, while the tip says "Peel the prawns but leave the tails on". 150 g of shell-on prawns gives far less meat than 150 g peeled, so the cook cannot tell which weight is meant. (Round 1 #10 asked for "peeled, tails on".) | "Raw king prawns (shrimp), peeled, tails on". It fits the about-24-character name limit only if shortened, e.g. "King prawns, peeled, tails on" plus "(shrimp)" in step 1. |
| 8 | MINOR | E15 | cards 01, 02, 03, 04, 07 | egg lines | "Eggs, beaten" / "Eggs, British Lion" give no size. Rule 2.2 says to name the egg size (large), and a medium egg against a large egg changes the egg-to-rice balance. | "Eggs (large), beaten"; "Eggs (large), British Lion". |
| 9 | MINOR | E135 | cards 01, 08, 11 | Toasted sesame oil | 5 g -> "1 tsp". At the tool's 4.53 g/tsp, 5 g is 1.10 tsp, so the US amount is 10% short, above the brief's about-8% line (the tool shows 10.0%). The effect on the dish is small. | Accept (1 tsp is the natural measure), or use 4.5 g -> 1 tsp if the rounding rule allows. |
| 10 | MINOR | E103 | alt text, pick 8 (card 07) | alt text | "...a fried egg on top" leaves out the crispy shallots that are clearly on the egg in the photo. Every other card's alt text names its garnish. | "...with chicken, a fried egg and crispy shallots on top. Recipe card." (95 characters) |

## Follow-up (round 1, reviews/friedrice_2026-12-08.md)
| R1 # | Status | Evidence |
|---|---|---|
| 1 (E155, E165 nasi goreng eggs: no pan) | FIXED | Step 4 moulds the rice onto 2 plates and wipes the wok. Step 5 fries the eggs "in the rest of the oil", whites fully set. "One wok" is now true. |
| 2 (E48 garlic left in on high) | FIXED | Step 2: "Lift out all the garlic". Step 4 stirs in half, step 5 tops with the rest. |
| 3 (no leftovers line) | PARTLY | Caption tip 3 now says to serve straight away, chill within 1 hour and not reheat again. "Eat within 24 hours" is missing: finding #1. |
| 4 (E149 US names) | FIXED | Raw king prawns (shrimp), Red (bell) pepper (05, 11), Pork mince (ground pork), coriander (cilantro) in 05 step 5, cornflour (cornstarch) in 11 step 1. |
| 5 (E153 Yangzhou oil split) | FIXED | Step 1 "Heat half the vegetable oil"; step 3 "Add the rest of the oil". |
| 6 (E161 peppercorns no heat) | FIXED | "Toast the peppercorns in a dry wok on medium 1 minute, until fragrant". |
| 7 (E61, E65 chillies / peppercorns) | ACCEPTED | D62 photo. The step now says "keeping a little back". The 2-chilli count matches the tip. |
| 8 (E60, E65 cashews) | FIXED | Step 4 "most of the cashews", step 5 "top with cashews". The photo shows 3 on top. |
| 9 (E10 chicken on top, 02 / 06) | ACCEPTED | D62, as listed in the brief. |
| 10 (E13 prawn line vs tip) | PARTLY | Tail visibility accepted. The line still does not say peeled, tails on (it now has no preparation at all): finding #7. |
| 11 (E13 chives) | FIXED | "Chives, cut in lengths". |
| 12 (E10, E66 specks card 09) | ACCEPTED | D62, as listed in the brief. |
| 13 (E12 seaweed names) | FIXED | Line "Toasted seaweed sheets", tagline and alt "toasted seaweed", step "seaweed strips" with the snipping tip. |
| 14 (E187 cover time) | FIXED | Cover badge "15–30 min"; the alt text matches. |
| 15 (E108 caption heat) | FIXED | "Once the rice goes in, keep the heat high...". Card 08 step 3 turns the heat to high. Card 11 still gives no heat: finding #2. |
| 16 (tamari) | FIXED | "Use tamari labelled gluten-free instead of soy sauce." |
| 17 (E103 alt text 6, 7, 11) | FIXED | 06 "...cashews and coriander on top"; 07 "...crispy basil and red chilli on top"; 11 "...dried chillies and peppercorns on top". |
| 18 (brief vs D63) | FIXED | dishes/friedrice.md: British Lion, whites fully set, yolk runny; eggs fry after plating in the wiped wok. |

## US conversions spot-checked (my own arithmetic, densities from tools/us_measures.py)
Rice 400 g / 158 = 2.53 cups -> 2½ ✓; oyster sauce 15 g / 6.0 = 2.5 tsp ✓; frozen sweetcorn 60 g / 136 = 0.441 cup ->
¼ cup + 3 tbsp (0.4375) ✓; beansprouts 80 g / 104 = 0.77 cup -> ¾ ✓; green beans 80 g / 110 = 0.73 -> ¾ (+3%) ✓;
Sichuan peppercorns 2 g / 2.0 = 1 tsp ✓; fish sauce 10 g / 6.0 = 1.67 tsp -> 1¾ (+5%) ✓; vegetable oil 42 g / 4.53 =
9.3 tsp -> 3 tbsp ✓; pineapple 150 g / 165 = 0.91 cup -> ¾ cup + 3 tbsp (0.9375, +3%) ✓; toasted sesame oil 5 g / 4.53
= 1.10 tsp -> 1 tsp (-10%), finding #9.

## What I checked and found correct
- A. I read all 13 slides line by line against the content file. All 91 lines, UK and US amounts, 55 steps and 33 tips match, with nothing cut off or overlapping. Each card's number, title, tagline and photo belong together. The cover has 11 / Fried Rice Dishes / Recipe Cards / Easy, One wok / 15–30 min / 11 Recipes / swipe cue / handle. The closing grid lists 01-11 in order with the caption's short names, plus save / share / follow and the handle.
- B. Every listed ingredient is used and every used ingredient is listed. Each garnish is visible in its photo and listed (cards 02 and 06: chicken on top, accepted under D62). Every card has 5 steps, a time for every step and 2 plates. The deliberate round-1 changes (07 plate-then-egg, 09 all garlic out, 05 cashews split, 04 oil split, 08 heat to high, 10 medium heat) read correctly. No tip contradicts a step, apart from #6.
- C. Rice is 200 g cooked a person (brief 180-250 g). Oil is 28 g, or 42 g where something is fried separately (07, 11). Eggs 2-3, soy 15-30 g, Yangzhou salt only. Nine of the ten conversions are within 6%. No gram figure appears in a step or tip; 1.5 cm carries (½ in).
- D. Every card reaches "steaming hot all through" (E189). Chicken and pork reach "no pink left", prawns "pink and opaque". Scrambled eggs cook until no liquid egg is left. The nasi goreng runny yolk follows D63 (British Lion in the line, whites fully set, a tip for other eggs). Frozen vegetables are stir-fried, beansprouts are ready-to-eat, and there is a kimchi fish/shrimp tip. No gelatin, enzyme or alcohol issues. The leftovers line is there but incomplete (#1).
- E. Names are the same across cards, spelling is UK, and the 11 flavours, garnishes and taglines are all different. Every photo is a dome on a gold-rim plate on cream (D59). The cover is the whole special fried rice (D64), with no spoon, no bite and nothing extra in frame.
- F. The hook is 93 characters, names the dish, and "one wok" is now true. Tips 1, 2 and 4 agree with the cards. I checked the allergen line against all 91 lines and it is complete (milk 09; cashew 05; egg 01-04, 07; gluten in every card except 04; fish 05, 06; crustaceans 03; molluscs 03, 06; sesame 01, 02, 08, 11; soy in every card except 04; label notes for shallots, char siu, kimchi, chilli oil, curry powder). There are 5 lower-case hashtags. The flavour list matches the grid. The 13 alt texts are 84-97 characters (pick 8 misses the shallots, #10). POSTING.md has the AI label step and the manual picking order.
