# Independent review: thaicurry (2026-12-08), round 2
Verdict: FAIL
Checked: 14 slides, 12 cards, 113 ingredient lines, 12 US conversions spot-checked

precheck.json: PASS (0 fails, 0 warnings). Its content_sha256 (5c5ed6d8…a718) equals the sha256 of content/thaicurry.json;
its caption_sha256 (af6d45aa…a006a6) equals the sha256 of content/thaicurry_caption.json. `pytest -q tests/`: 129 passed.

| # | Severity | Error id | Slide / card | Field | Problem | Suggested fix |
|---|---|---|---|---|---|---|
| 1 | MAJOR | NEW | 06 / card 05 Yellow Chicken + caption allergen line | allergens | Shop-bought crispy fried shallots are often coated in wheat flour (and US "crispy fried onions", the density this post uses for them, are made with wheat flour). The caption lists gluten for each card that has it: Red Pumpkin, Green Tofu & Veg and Khao Soi. It does not list Yellow Chicken. A coeliac reader is told this card is gluten-free apart from the general "check the labels". Round 1 graded the panang peanut gap (#5) the same way. | Add to the allergen line: "Crispy fried shallots often contain wheat flour (Yellow Chicken): check the label." Or add "gluten (… Yellow Chicken if the shallots contain wheat)". |
| 2 | MINOR | E155, E161 | 13 / card 12 Khao Soi | step 4 | "Fry the dry quarter … until crisp; it spits, so stand back." The heat, cue and warning are now there, but the step still does not say where the crisp noodles go afterwards (rule 4.1: "drain on kitchen paper"). | "…until crisp (it spits, so stand back); drain on kitchen paper." Shorten elsewhere if it runs long. |
| 3 | MINOR | E155 | 12 / card 11 Green Tofu & Veg | step 2 | "…until golden; lift out." says to lift the tofu out but not where to put it. | "…until golden; lift onto a plate." |
| 4 | MINOR | E12 | 05 / card 04 Panang (step 5), 07 / card 06 Red Duck (step 4) | ingredient name | The method calls the coconut milk "the milk" ("Add the milk, duck…", "swirled with the kept milk"). The list says "Coconut milk", and a beginner could reach for dairy milk. | "Add the coconut milk, duck…" and "…with the kept coconut milk and basil" (or "the kept 2 tbsp"). |
| 5 | MINOR | NEW | 04 / card 03 Massaman | step 4 | "…on low 12 minutes; rest 10." is cut short. Every other card says "then rest 10 minutes". | "…12 minutes, then rest 10 minutes." Drop "Meanwhile," if it no longer fits. |
| 6 | MINOR | E150 | all 12 cards | list order | Rule 2.2 says savoury lists follow the order of use. On every card the protein comes first, but step 2 uses the paste (and the oil or coconut milk) first. The vegetables are listed after the fish sauce and sugar, which go in last. | If protein-first is the house layout for this post, record it in DECISIONS. Otherwise reorder the lists to paste, coconut milk, protein, vegetables, fish sauce, sugar. |
| 7 | MINOR | E149 | 03 / card 02 Red Beef; 09 / card 08 Red Prawn | US names | Card 02's "Red pepper" has no US name (bell pepper). Card 08's "Fresh coriander" has no "(cilantro)" and its king prawns have no "(US: jumbo shrimp)". Card 02 and card 07 give those names, but every card is read on its own. | "Red (bell) pepper"; card 08 step 5 "…and coriander (cilantro)"; add the shrimp name to tip 3. |
| 8 | MINOR | NEW (rule 4.4) | 02 / card 01 Green Chicken; 07 / card 06 Red Duck | tips | Card 01 has no finish tip, and its tip 1 ("fry the paste until it smells fragrant") repeats step 2 and caption tip 1. Card 06's tips are success, ingredient and ingredient, with no finish tip. | Card 01: replace tip 1 with a finish tip (e.g. "Tear the basil just before serving so it stays green"). Card 06: make one tip about the finish (e.g. "Serve the duck skin side up so it stays crisp"). |
| 9 | MINOR | NEW (rule 4.4) | 11 / card 10 Red Pumpkin; 12 / card 11 Green Tofu & Veg | tips | "Many red pastes contain shrimp: check the label says vegan" and "Many green pastes contain shrimp: check the label says vegan" are the same tip on two cards. The list line on each card already says "Vegan … curry paste". | Keep it on one card. On the other use a different ingredient tip (e.g. card 10: "Kabocha or butternut both hold their shape"). |
| 10 | MINOR | E31 | 09 / card 08 Red Prawn | tip 3 | "…or use 400 g (14 oz) peeled" says 400 g peeled is the same as 600 g whole. Head-on, shell-on king prawns give roughly 50–60% meat, so 600 g whole is about 300–360 g peeled. | "…or use 350 g (12 oz) peeled". Or raise the whole prawns to 750 g (1 lb 10 oz) to match card 07's 400 g. |
| 11 | MINOR | NEW | 12 / card 11 Green Tofu & Veg | tagline | "crunchy vegetables", but step 4 simmers the broccoli 5 minutes "until the broccoli is tender". | "Golden tofu and tender-crisp vegetables, all plant-based." Or drop "crunchy". |
| 12 | MINOR | NEW | 06 / card 05 Yellow Chicken; 10 / card 09 Jungle Pork | photo vs prep | At 2x, card 05's potatoes are large wedges, not "2 cm cubes" as the line and tip 1 say. Card 09's baby corn is whole cobs, not "halved". | Accept at phone size. Retake only if these cards are re-run. |
| 13 | MINOR | NEW | 13 / card 12 Khao Soi | photo colour | The soup is bright turmeric-yellow. Red curry paste with coconut milk and stock cooks to orange-red. The yellow fits khao soi made with curry powder, which is only an optional tip here. | Accept, or retake with "orange-red curry broth". Alternatively make the curry powder a listed line, if the list has room. |
| 14 | MINOR | E61 | 13 / card 12 Khao Soi | photo | The drumstick's thick end is still torn and gnarled, with exposed fibrous meat and dark char spots. This is round 1 #15; the lime half of that finding is fixed. | Accept at phone size, or retake if another khao soi job runs. |
| 15 | MINOR | E103 | alt text 04_massaman | alt text | The alt text says "chopped peanuts", but the photo shows whole halves. Round 1 #16 accepted the photo, but the alt text should describe what is shown. | "…with potato and roasted peanuts beside jasmine rice. Recipe card." |
| 16 | MINOR | E113 | dishes/thaicurry.md | brief vs card | The brief's food-safety line still says "braised beef and duck: until tender". Card 06 now says "until no pink is left", and caption tip 3 says the same. | Update the brief: "duck: until no pink is left". |
| 17 | MINOR | NEW | caption.txt | allergen line | "Panang paste often contains peanuts (Panang): check the label." The "(Panang)" repeats the name. Massaman paste can also contain peanuts, which the brief notes, but the line does not say so for the paste (only for the garnish). | "Panang and massaman pastes often contain peanuts: check the label." |

## Standout issues first (for Albert)
- **One MAJOR:** the yellow chicken's crispy shallots often contain wheat flour, and the allergen line does not name gluten for that card.
- All 28 round-1 findings are fixed, accepted or nearly fixed: aubergine and grapes are listed, the panang photo now has Thai basil, the tofu is fried first, the vegan pastes and the rice-safety line are in, and the names match everywhere.
- Small leftovers: the khao soi crisp noodles do not say "drain on kitchen paper", the tofu "lift out" does not say where, two cards call coconut milk "the milk", the massaman rice says "rest 10." with no unit, and the two vegan cards share the same tip.

## Follow-up of round 1 (reviews/thaicurry_2026-12-08.md)
| R1 # | Status | Evidence |
|---|---|---|
| 1 aubergine not listed | FIXED | Card 01 "Aubergine, sliced 150 g / 1¾ cups"; step 4 "beans and aubergine (eggplant)"; alt 01 and 02 say aubergine. |
| 2 grapes not listed | FIXED | Card 06 "Red grapes 8"; step 4 adds them; alt 07 says grapes; 2 grapes a bowl in the photo. |
| 3 head-on prawns vs "peeled" | FIXED (by decision) | The line is now "Raw whole king prawns 600 g"; tip 3 says peel at the table. At 2x the brown bits are the prawns' legs. See #10 for the peeled equivalent. |
| 4 panang lime leaf vs basil | FIXED | Retake 04_panang_r_s7 shows 3 Thai basil leaves and a coconut swirl. Tip 3 (lift the leaves out) now agrees, and the brief's garnish matches. |
| 5 "nutty" / panang peanuts | FIXED | The tagline reads "Thick and rich, with fragrant lime leaves." The caption warns about panang paste. See #17 for wording. |
| 6 vegan paste | FIXED | The list lines say "Vegan red/green curry paste" and both tips say "vegan". See #9 for the repeat. |
| 7 tofu fried in the paste | FIXED | Step 2 fries the tofu in 28 g oil until golden and lifts it out; step 3 fries the paste; step 4 returns the tofu. See #3. |
| 8 leftover-rice line | FIXED | Caption tip 4: "cool it and chill within 1 hour, eat within a day, and reheat once until steaming hot". |
| 9 list placement | FIXED | "Also needed" is on all 12 cards. |
| 10 "20 minutes" tagline | FIXED | Card 08: "Sweet, sour and hot, and quick to make." |
| 11 khao soi noodle frying | PARTLY | Noodles drained and patted dry, medium-high heat and a spit warning are in. Draining the fried noodles is not (#2). |
| 12 brief out of date | FIXED | The brief says 4 drumsticks and gives the panang garnish (coconut swirl + Thai basil). See #16 for the remaining duck line. |
| 13 SOURCES.md | FIXED | All 13 photos have job, image and notes rows. |
| 14 "Kaffir" | FIXED | The line reads "Makrut lime leaves"; the tips say "lime leaves". |
| 15 khao soi lime / drumstick | PARTLY | The line now says "Lime, sliced", which matches the photo. The warped, charred drumstick end is unchanged (#14). |
| 16 peanut halves | ACCEPTED | Kept as a minor (SOURCES.md note). The alt text still says "chopped" (#15). |
| 17 jungle carrot strips | ACCEPTED | A few orange strips are still visible. The broth is semi-clear and thinner than the coconut curries; the alt text says "thin broth". |
| 18 lychee prep | FIXED | "Lychees (peeled and stoned, or tinned) can replace the grapes." |
| 19 duck board / cue | FIXED | "…6 minutes; slice thinly on a board"; step 4 "until no pink is left". |
| 20 prawn tip cue | FIXED | "take the pan off the heat once pink and opaque". |
| 21 red beef tips | FIXED | Tip 3 is a finish tip (coriander just before serving); "so it stays tender" appears once. |
| 22 brand name | FIXED | "some Thai brands are much hotter" on card 01 and in the caption. |
| 23 pork tenderloin | FIXED | Tip 3: "pork fillet (US: tenderloin)". |
| 24 potato size | FIXED | "Waxy potatoes, 2 cm cubes" and tip 1 "2 cm (¾ in)". |
| 25 oil "+ ¼ tsp" | FIXED | 14 g = 1 tbsp, 28 g = 2 tbsp, 54 g = ¼ cup. |
| 26 water only in steps | ACCEPTED | House pattern (E177); the amounts carry US measures in the steps. |
| 27 three names per curry | FIXED | The closing grid, caption list and card `short` values are identical (Red Prawn, Red Pumpkin, Green Tofu & Veg…). |
| 28 alt text vs photos | PARTLY | Cards 02, 05 and 07 are right now. Alt 04 still says "chopped peanuts" (#15). |

## US conversions spot-checked (densities from tools/us_measures.py)
- aubergine 150 g / 82 g per cup = 1.83 cups vs 1¾ (-4%) ✓
- green beans 100 g / 110 = 0.91 cup vs ¾ cup + 3 tbsp = 0.94 (+3%) ✓; 150 g = 1.36 vs 1⅓ ✓
- vegetable oil 14 g / 4.5 g per tsp = 3.1 tsp vs 1 tbsp (-4%) ✓; 28 g = 6.2 tsp vs 2 tbsp (-3%) ✓; 54 g = 12 tsp = ¼ cup ✓
- coconut milk 400 g / 241 = 1.66 cups vs 1⅔ ✓
- pineapple 200 g / 165 = 1.21 vs 1¼ (+3%) ✓; 150 g = 0.91 vs 0.94 ✓
- potatoes 300 g / 150 = 2 cups ✓
- crispy shallots 15 g / 56 = 12.9 tsp vs ¼ cup + 1 tsp ✓
- peanuts 40 g / 146 = 13.2 tsp vs ¼ cup + 1 tsp ✓
- whole prawns 600 g = 21.2 oz vs 1 lb 5 oz ✓
- fish sauce 30 g / 6 = 5 tsp = 1 tbsp + 2 tsp ✓

## Tools run
- `python tools/errors.py review`: I checked every listed id against every card (E10, E12, E13, E31, E61, E103, E113, E149, E150 and E155 occur; E170, E174, E175, E176 and E178 from round 1 are clear).
- `python tools/photo_check.py post content/thaicurry.json`: 15 candidates. All are benign (rice-grain highlights, pineapple "eyes", flecks in the green sauce, the tofu crust). No lone dark dots.
- 2x crops of the garnish on cards 01, 03, 04, 05, 06, 08, 09 and 12. No tip gives a count. The listed counts agree with the photos: 8 tomatoes and 8 grapes for 4 (2 of each a bowl), 1 drumstick a bowl, 1 lime slice, 3 basil leaves.

## What I checked and found correct
- A. Slide text vs content: every line, UK/US amount, step and tip on all 12 cards matches content/thaicurry.json word for word. Nothing is cut off or overlapping. Card numbers, titles, taglines and photos belong together. The cover has 12, the title, Recipe Cards, the Easy / 25 min–1½ h / 12 Recipes badges, the swipe cue and the handle. The closing slide has all 12 in order, named as the shorts, with save, share, follow and the handle.
- B. Completeness: every listed ingredient is used in the method or is the garnish, and every method ingredient is listed (water accepted, E177). Every card has 5 steps, a heat or cue on each heating step, a time on each wait, a protein doneness cue, and serves 4 = "4 bowls". The garnishes in the photos match the lists (apart from #12–#14).
- C. Quantities: the brief's formula holds on every card (60 g paste, 400 g coconut milk, 500 g meat or 400 g tofu / peeled prawns, 30 g / 9 g seasoning, 300 g rice). Massaman's 2 + 60 + 25 minutes fits the 1½ h badge. All 12 conversions checked are within 8%. Gram figures in steps and tips carry US measures.
- D. Safety: no gelatin, raw egg or alcohol. Chicken, pork, duck and drumsticks say no pink left (drumsticks near the bone); prawns are pink and opaque; sirloin is no longer pink. The caption has the leftover-rice line, and the khao soi frying step warns that it spits. The one gap is the allergen in #1.
- E. Consistency: every flavour, garnish and tagline is different. Names are the same across cards (Coconut milk (full-fat), Soft light brown sugar, Jasmine rice, Vegetable oil, Makrut lime leaves). UK spelling and en dashes are used throughout. The house style is the gold-rimmed shallow bowl with a rice dome (D40; khao soi by design without one). The cover shows the whole dish. There are no spoons, hands or text in any photo.
- F. Caption pack: the hook is 87 characters and honest. There are 5 lower-case specific hashtags. The flavour list matches the closing slide. All 4 tips agree with the cards, with no brand names. All 14 alt-text lines are 87–99 characters and the cards say "Recipe card." POSTING.md has the AI label step and pick order, which work by hand. Apart from #1 and #17, the allergen line is right on fish (10 cards), crustaceans, soy, gluten, egg and peanuts.
