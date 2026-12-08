# Independent review: thaicurry (2026-12-08)
Verdict: FAIL
Checked: 14 slides, 12 cards, 112 ingredient lines, 22 US conversions spot-checked

Round 1. There are no earlier reviews of this post, so there is nothing to follow up.
precheck.json: PASS. Its content_sha256 (b3f4145d…820a) equals the sha256 of content/thaicurry.json.

| # | Severity | Error id | Slide / card | Field | Problem | Suggested fix |
|---|---|---|---|---|---|---|
| 1 | MAJOR | E10 | 02 / card 01 Green Chicken (and 01 cover) | photo vs list | The photo shows 3-4 large chunks of aubergine (eggplant), and so does the cover. Aubergine is in no list line; only tip 3 offers it as an optional extra with no amount. A cook who copies the photo has to guess how much to buy. | Either add a line "Aubergine (eggplant), in chunks" with grams (base is at 6 lines, so it would mean merging lines), or retake the photo and cover without aubergine. Alt text 02 then needs to match. |
| 2 | MAJOR | E10 | 07 / card 06 Red Duck | photo vs list | The photo shows 2 dark red grapes beside the tomatoes and pineapple. Grapes appear only in the optional tip ("red grapes or lychees"), with no amount. | Retake without grapes, or make them a listed ingredient. The alt text ("duck, pineapple, tomatoes and Thai basil") leaves them out either way. |
| 3 | MAJOR | E61, NEW | 09 / card 08 Red Prawn & Pineapple | photo vs list | At 2x the prawns are whole and head-on, with legs and long antennae. The list says "Raw king prawns, peeled", and card 07's prawns are correctly peeled with the tails on. There are also brown chopped bits, like garlic or nuts, on the prawns, and no list line accounts for them. | Retake with "peeled king prawns, tails on, no heads or legs", using card 07's wording. |
| 4 | MAJOR | E61, E48, E113 | 05 / card 04 Panang | garnish | The garnish in the photo is one glossy lime leaf with a thin stem, not Thai basil, which is what the list, step 5 and the alt text say. Tip 3 says to "lift [the lime leaves] out before eating", which contradicts a lime leaf served on top. The dish brief's flavour table says the garnish is "coconut swirl + shredded lime leaf", so the card and the brief disagree. | Pick one. Either (a) basil: retake the photo with Thai basil leaves; or (b) shredded lime leaf: change the line, step 5, the alt text and tip 3 (e.g. "shred 1 leaf very finely for the top"), and update the brief. |
| 5 | MAJOR | E100, E95 | 05 / card 04 Panang + caption allergen line | tagline / allergens | The tagline says "Thick, nutty and rich", but the recipe has no nuts. The nutty taste comes from the paste, and most panang pastes contain peanuts. The caption's allergen line names peanuts for Massaman only, and the brief also mentions only massaman pastes. A peanut-allergic reader is told the panang is nut-free apart from the general "check the label". | Add "panang and massaman pastes often contain peanuts: check the label" to the allergen line. Either drop "nutty" from the tagline or say where it comes from. |
| 6 | MAJOR | NEW | 11 + 12 / cards 10 Pumpkin and 11 Green Tofu & Veg | list line / tagline | Card 11's tagline says "all plant-based", but the list line is a plain "Thai green curry paste". The card's own tip says many contain shrimp, so the claim holds only if the cook buys a vegan paste. Card 10 has the same issue, and the two cards' tips also disagree ("vegetarian one" on 10, "vegan one" on 11). | Name it in the list line: "Thai red curry paste (vegan)" / "Thai green curry paste (vegan)". Use one word ("vegan") in both tips and in the caption tip. |
| 7 | MAJOR | NEW | 12 / card 11 Green Tofu & Veg | method order | Step 2 fries the paste in 15 g of oil for 2 minutes. Step 3 then adds the tofu and "fry 4 minutes, until golden" in the same paste. That is 6 minutes of frying paste in 1 tbsp of oil, so the paste is likely to catch and burn, and tofu in paste does not turn golden. This contradicts tip 1 (press it "so it fries golden"). | Fry the tofu first in the oil until golden and lift it onto a plate. Then fry the paste in the same pan, add the coconut milk and veg, and return the tofu at the end. |
| 8 | MAJOR | NEW (rule 4_method 4.3) | caption | rice safety | Every card except khao soi serves jasmine rice. The dish brief says "chill leftovers within an hour (caption)", and rule 4.3 requires a tip or caption line on leftover rice (chill within an hour, eat within a day, reheat once until steaming hot). Neither the caption nor any card has it. The biryani caption did. | Add a caption tip: "Leftover rice: cool and chill it within an hour, eat it within a day and reheat it once, until steaming hot." |
| 9 | MAJOR | E136 | 06, 07, 10, 12 / cards 05, 06, 09, 11 (oil on all cards) | list placement | Ingredients cooked in the curry are listed only under "Rice & finish": onion (05, step 3), cherry tomatoes (06, step 4), bamboo shoots (09, step 3) and baby corn (11, step 4). The vegetable oil that fries the paste is also under "Rice & finish" on every card. A cook laying out the curry from the first list misses them. | Rename the second section to something that covers both uses (e.g. "Also & to finish") or move the lines. Rule 2.3 allows combining garnish lines to free space. |
| 10 | MAJOR | NEW | 09 / card 08 Red Prawn & Pineapple | tagline | "Ready in 20 minutes" cannot be true from the card: step 1's rice alone is 12 + 10 minutes plus rinsing, and the cover badge says the fastest is 25 min. | Change to "ready in 25 minutes" or drop the time. |
| 11 | MAJOR | E148, E155, E161 | 13 / card 12 Khao Soi | step 3 | "Cook the noodles…; drain. Fry a quarter of them in the rest of the oil until crisp." Boiled, wet noodles go into about 45 g of hot oil with no warning that they spit and no heat level. The step also never says where the crisp noodles go afterwards (draining on kitchen paper). The usual method is to dry them or fry a quarter of the noodles uncooked. | E.g. "Fry a quarter of the dry noodles in the rest of the oil over a medium-high heat until crisp (it spits); drain on kitchen paper. Cook the rest as the packet says." |
| 12 | MAJOR | E113 | dishes/thaicurry.md | brief vs card | The brief's formula says khao soi uses "8 drumsticks", but the card has 4. SOURCES.md explains why (one per bowl), but the brief was not updated. The brief's panang garnish (coconut swirl + shredded lime leaf) also differs from the card's Thai basil (see #4). | Update the brief (khao soi 4 drumsticks; panang garnish as finally chosen). |
| 13 | MINOR | E70 | assets/thaicurry/SOURCES.md | photo sources | SOURCES.md has one row (12_khaosoi.jpg). The other 12 photos (01-11 and cover.jpg) have no job, seed or pick recorded. The file is 192 bytes and is dated after the khao soi retake, so it looks as if that write replaced the earlier contents. | Restore or rewrite the rows for all 13 photos (job thaicurry_v1, seed, pick) and append rather than overwrite. |
| 14 | MINOR | NEW | 05 / card 04 Panang | ingredient name | "Kaffir lime leaves": "kaffir" is a slur in South Africa, and many UK/US publishers now write "makrut lime leaves" or just "lime leaves". | Rename to "Makrut lime leaves" or "Lime leaves (makrut)" on the line and in both tips. |
| 15 | MINOR | E61 | 13 / card 12 Khao Soi | garnish | The photo shows a round half-wheel slice of lime, but the line says "Lime, cut into wedges". The drumstick's thick end also looks warped (a gnarled, fibrous dark end) and has charred spots that a drumstick simmered in soup would not have. | Acceptable at phone size. Retake if another khao soi job runs; otherwise change the line to "Lime, sliced". |
| 16 | MINOR | E61 | 04 / card 03 Massaman | garnish | At 2x the peanuts are whole halves, not "chopped" as the line and step 5 say. | Either "Roasted peanuts" (halves) or retake. Low priority. |
| 17 | MINOR | E10, NEW | 10 / card 09 Jungle Pork | photo | There are thin orange strips like carrot in the broth that no list line has. The broth is opaque and creamy-looking, like a coconut curry, while the tagline says "brothy, made without coconut milk". | Retake with "a thin, clear, red-orange broth" if re-running; otherwise accept. |
| 18 | MINOR | E139, E167 | 07 / card 06 Red Duck | tip 3 | "Red grapes or lychees… add a handful with the pineapple": lychees have a stone and a shell, and the tip does not say to peel and stone them (or to use tinned). | "…peeled and stoned (or tinned, drained)…". |
| 19 | MINOR | E155, NEW | 07 / card 06 Red Duck | step 2 / step 4 | "Fry the duck… 6 minutes; slice thinly" does not say to lift it onto a board, and the cue in step 4, "until the duck is tender", is vague for sliced breast. | "…6 minutes; lift onto a board and slice thinly." Step 4: "…until the duck is cooked through." |
| 20 | MINOR | E48 | 08 / card 07 Green Prawn | tip 1 | "Take the pan off the heat as soon as they turn pink" is looser than the safety cue in step 4 ("until pink and opaque"). | "…as soon as they are pink and opaque." |
| 21 | MINOR | NEW (rule 4_method 4.4) | 03 / card 02 Red Beef | tips | Tips 1 and 3 both say "so it stays tender", and tip 3 repeats step 4. None of the three is a finish tip (garnish, serving or storage). | Replace tip 3 with a finish tip (e.g. Thai basil, or a squeeze of lime). |
| 22 | MINOR | NEW (rule 2.1 / 4.1) | 02 / card 01 + caption tip 2 | brand name | "Mae Ploy is much hotter": the rules say no brand names on cards. | "Some Thai-brand pastes are much hotter: start with 1 tbsp." Or keep it if Albert approves an exception. |
| 23 | MINOR | E149 | 10 / card 09 Jungle Pork | name | "Pork fillet" is called pork tenderloin in the US, and the card gives no US name. | "Pork fillet (tenderloin), thinly sliced". |
| 24 | MINOR | E13 | 06 / card 05 Yellow Chicken | prep | The line says "in chunks" while tip 1 says "cut the potatoes small" so they are done in 15 minutes. No size is given. | "Waxy potatoes, in 2 cm (¾ in) chunks". |
| 25 | MINOR | NEW (rule 3_quantities 3.7) | all cards | US measure | "Vegetable oil 15 g / 1 tbsp + ¼ tsp": rule 3.7 says no "+ ¼ tsp" tails unless the amount is tiny. 1 tbsp is 13.6 g (-9%). | Use 14 g = 1 tbsp, or let the tool round to "1 tbsp". |
| 26 | MINOR | NEW (rule 2.4) | 04 / card 03 Massaman (and the rice step on 11 cards) | water | Step 2 adds "250 ml (1 cup) water" and every rice step uses "480 ml (2 cups) water", but no list has water. This is minor, because the amounts are in the steps. | Accept as house pattern (as biryani) or add to the lists. |
| 27 | MINOR | NEW (section F) | caption flavour list vs slides | names | The caption list says "Red Prawn & Pineapple", "Pumpkin" and "Green Tofu & Veg". The closing slide says "Prawn & Pineapple", "Pumpkin" and "Tofu & Veg", and the card titles say "Red Pumpkin Curry" and "Green Tofu & Veg Curry". So the three places use three different sets of names. | Use the same names on the closing slide and in the caption (e.g. the caption_name values on both). |
| 28 | MINOR | E103 | alt_text (02, 05, 07, 10) | alt text | The alt text does not describe what the photos show: aubergine (02), a lime leaf rather than basil (05), grapes (07), carrot (10). It will follow whatever fixes #1-#4 and #17 make. | Regenerate after the photo and list fixes. |

## Standout issues first (for Albert)
- **Photos that show what the card doesn't list:** aubergine on the green chicken (and the cover), grapes on the duck, head-on unpeeled prawns on red prawn, and a lime leaf instead of basil on panang.
- **Allergens:** "nutty" panang, but the allergen line names peanuts only for massaman. The tofu and pumpkin cards claim "plant-based" while listing an ordinary curry paste.
- **Method:** the tofu fries in the paste after it (the paste burns), and the khao soi crispy noodles are wet noodles dropped into hot oil.
- **Caption:** it has no leftover-rice safety line.
- **Housekeeping:** SOURCES.md lost 12 of its 13 rows, and the dish brief still says 8 drumsticks.

## US conversions spot-checked (densities from tools/us_measures.py)
All within about 8% unless noted:
- coconut milk 400 g / 241 = 1.66 cups (1⅔ ✓)
- curry paste 60 g / 5 g per tsp = 12 tsp (¼ cup ✓)
- fish sauce 30 g / 6 = 5 tsp (1 tbsp + 2 tsp ✓)
- brown sugar 9 g / 213 per cup = 2.0 tsp ✓
- green beans 150 g / 110 = 1.36 (1⅓ ✓) and 100 g = 0.91 (¾ cup + 3 tbsp = 0.94 ✓)
- jasmine rice 300 g / 185 = 1.62 (1⅔ +3% ✓)
- vegetable oil 60 g / 4.5 per tsp = 13.3 tsp (¼ cup + 1 tsp ✓)
- red pepper strips 150 g / 92 = 1.63 (1⅔ ✓)
- potatoes 400 g / 150 = 2.67 (2⅔ ✓) and 300 g = 2 ✓
- peanuts 40 g / 146 = 13.2 tsp (¼ cup + 1 tsp ✓)
- fried shallots 15 g / 56 = 12.9 tsp (¼ cup + 1 tsp ✓)
- pineapple 150 g / 165 = 0.91 ✓ and 200 g = 1.21 (1¼ +3% ✓)
- chicken stock 500 g / 240 = 2.08 (2 cups -4% ✓)
- soy sauce 30 g / 5.3 = 5.7 tsp (2 tbsp +6% ✓)
- pumpkin seeds 15 g / 129 = 5.6 tsp (2 tbsp +7%, borderline ✓)
- broccoli 200 g / 91 = 2.2 (2¼ ✓)
- bamboo shoots 100 g / 131 = 0.76 (¾ ✓)
- meat 500 g = 17.6 oz (1 lb 2 oz ✓), 400 g = 14.1 oz ✓, 600 g = 21.2 oz (1 lb 5 oz ✓)
- egg noodles 250 g = 8.8 oz (8¾ ✓); baby corn 100 g = 3.5 oz ✓
- water 480 ml = 2.03 cups ✓ and 250 ml = 1.06 cups ✓

## Tools run
- `python tools/errors.py review`: every listed error was checked against every card. The ids are in the table.
- `python tools/photo_check.py post content/thaicurry.json`: 14 candidates. All are benign: rice-grain highlights, the natural "eyes" on the pineapple, and spice flecks in the green sauce on the cover. No lone dark dots.
- I cropped every photo's curry and garnish at 2x. No tip gives a count; I checked the listed counts: cherry tomatoes 8 for 4 (2 in the photo ✓), 1 drumstick a bowl (✓), 1 chilli sliced for 4 (2-3 slices a bowl ✓).

## What I checked and found correct
- A. Slide text vs content: every ingredient line, UK and US amount, step and tip on all 12 cards matches content/thaicurry.json word for word. Nothing is truncated or overlapping. The cover has 12, the title, Recipe Cards, the Easy / 25 min–1½ h / 12 Recipes badges, the swipe cue and the handle. The closing slide has all 12 in order, matching the shorts, with save, share, follow and the handle.
- B. Completeness: apart from #1-#4, #9, #17 and #26, every list line is used in the method and every method ingredient is listed. Every card has 5 steps, serves 4 with "4 bowls", and has a doneness cue on every protein.
- C. Quantities: the brief's formula is followed (400 g coconut milk, 60 g paste, 500 g meat / 400 g prawns or tofu, 30 g / 9 g seasoning, 300 g rice). The massaman time fits the 1½ h badge. All US conversions checked are within 8%. Gram figures in steps carry US measures.
- D. Safety: there are no enzyme fruits with gelatin (no gelatin in the post), no raw egg and no alcohol. The chicken, pork and drumstick cues say no pink; the prawns are pink and opaque. Leftover rice (#8) and the noodle frying (#11) are the gaps.
- E. Consistency: every flavour and tagline is different. Names match across cards (Coconut milk (full-fat), Soft light brown sugar, Jasmine rice). The spelling is UK and ranges use en dashes. The house style is the gold-rimmed shallow bowl with a rice dome (D40; khao soi by design without rice). The cover shows the whole dish, with no spoon, hands or text in any photo.
- F. Caption: the hook is 87 characters and honest. There are 5 lower-case hashtags. Each of the 14 alt-text lines is under 100 characters, in pick order, and the cards say "Recipe card." The allergen line is right on fish (10 cards), crustaceans, soy, gluten (soy sauce and noodles) and egg, apart from #5. POSTING.md has the AI label step and workable steps for posting by hand.
