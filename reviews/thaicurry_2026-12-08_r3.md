# Independent review: thaicurry (2026-12-08), round 3
Verdict: FAIL
Checked: 14 slides, 12 cards, 113 ingredient lines, 20 US conversions spot-checked

precheck.json: PASS (0 fails, 0 warnings). Its content_sha256 (6d876fba…d2c9) equals the sha256 of content/thaicurry.json.
Its caption_sha256 (e289012a…8424) equals the sha256 of content/thaicurry_caption.json. `pytest -q tests/`: 130 passed.

| # | Severity | Error id | Slide / card | Field | Problem | Suggested fix |
|---|---|---|---|---|---|---|
| 1 | MAJOR | E179, E100 | 10 / card 09 Jungle Pork, 13 / card 12 Khao Soi; caption allergen line | allergens | Both cards list "Chicken stock 500 g". Shop-bought chicken stock (cubes, stock pots, liquid stock) very often contains celery, one of the UK's 14 allergens. The allergen line does not mention celery anywhere. It names gluten and peanut risks for shop-bought shallots and pastes, but not for stock. tools/caption.py has a `celery` rule but no `stock` rule, so the generator cannot see it. This is the same gap as round 2's crispy shallots (MAJOR). | Add a caption.py rule for "stock" with a label note, e.g. "Shop-bought stock often contains celery (Jungle Pork, Khao Soi): check the label." Add a test like test_crispy_shallots_gluten. |
| 2 | MINOR | E48 | 07 / card 06 Red Duck | tip 2 vs step 4 | Tip 2 says "Lay the duck slices on top, skin up, so the skin stays crisp." Step 4 says "Add the coconut milk, duck, pineapple…; simmer 5 minutes", which reads as stirring the duck into the sauce. The tip does not say when "on top" applies: in the pan during the 5-minute simmer, or in the bowl. If it means the bowl, the step has already soaked the skin. | Step 4: "…lay the duck on top, skin up; simmer 5 minutes, until no pink is left." Tip 2 then becomes a different finish tip, or it says "Keep the skin above the sauce while it simmers so it stays crisp." |
| 3 | MINOR | E61 | 02 / card 01, 05 / card 04, 07 / card 06; cover | photo garnish | At 2x the "Thai basil" on these photos has broad, rounded, cupped leaves on green stems, which is sweet (Italian) basil. Thai basil has narrower pointed leaves and purple stems. At phone size most readers will not notice. | Accept at phone size. If any of these is retaken, prompt "Thai basil: small pointed leaves, purple stems". |
| 4 | MINOR | E95, E51 | 03 / card 02 Red Beef; 05 / card 04 Panang | tagline / list vs photo | Card 02's tagline promises "Tender strips of steak", and cards 02 and 04 list "Sirloin steak, sliced". Both photos show chunky, cube-like pieces of beef, not thin strips or slices. The card 02 tip ("slice thinly across the grain") points the other way from its photo. | Accept at phone size (as round 2 #12 did for the potato cubes), or retake with "thin strips of sliced beef". Do not change the method, which is right for sirloin. |
| 5 | MINOR | NEW (rule 4.4) | 10 / card 09 Jungle Pork; 04 / card 03; 06 / card 05 | tips | Card 09's three tips are success, ingredient and success: there is no finish tip (garnish, serving, storage). Card 03 tip 1 ("Massaman is mild and slightly sweet: the gentlest curry here") and card 05 tip 2 ("Yellow curry is the mildest paste after massaman: good for children") describe the dish but give the cook nothing to do (rule 4.4: "true and actionable"). | Card 09: replace tip 1 or 3 with a finish tip (e.g. "Serve with extra rice: the broth is hot and thin."). Optional: make the two "mild" tips actionable (e.g. "Mild and slightly sweet: a good first curry for children."). |
| 6 | MINOR | E113 | dishes/thaicurry.md | brief vs caption | The Allergens section still says "(the caption says check the label for panang)". It does not mention the gluten in shop-bought crispy shallots (Yellow Chicken). The caption now covers panang and massaman pastes and the shallots. | Update the brief: "Panang and massaman pastes often contain peanuts; crispy fried shallots are often floured (gluten, Yellow Chicken): the caption says check the label." Add the celery note once #1 is fixed. |

## Standout issues first (for Albert)
- **One MAJOR:** the jungle pork and khao soi cards use chicken stock, and shop-bought stock usually contains celery, a UK allergen. The allergen line does not mention celery.
- All 17 round-2 findings are fixed (13) or accepted (4). The khao soi noodles now drain on paper, the tofu goes onto a plate, "coconut milk" is written in full, the massaman rice says "10 minutes", the US names are in, the prawn equivalent is 340 g, and the shallot gluten note and the panang/massaman peanut note are in the caption.
- Small leftovers: the duck tip "skin up" does not match step 4, which simmers the duck in the sauce. The "Thai basil" in three photos looks like Italian basil. The "strips" of beef show as chunks. Card 09 has no finish tip.

## Follow-up of round 2 (reviews/thaicurry_2026-12-08_r2.md)
| R2 # | Status | Evidence |
|---|---|---|
| 1 shallots gluten (MAJOR) | FIXED | Caption: "gluten (Yellow Chicken, Red Pumpkin, Green Tofu & Veg, Khao Soi)" plus "Shop-bought crispy fried shallots are often coated in wheat flour: check their label." Generated by caption.py (`gluten_shallots`). |
| 2 khao soi drain | FIXED | Card 12 step 4 (slide 13): "…until crisp (it spits); drain on paper." Step 3 already names kitchen paper. |
| 3 tofu "lift out" | FIXED | Card 11 step 2 (slide 12): "…until golden; lift onto a plate." |
| 4 "the milk" | FIXED | Card 04 step 5: "swirled with the kept coconut milk and basil"; card 06 step 4: "Add the coconut milk, duck…". |
| 5 "rest 10." | FIXED | Card 03 step 4: "Meanwhile, simmer the rinsed rice, covered, in 480 ml (2 cups) water on low 12 minutes; rest 10 minutes." |
| 6 list order | ACCEPTED | Protein first is the house order for these curry cards (decision). |
| 7 US names | FIXED | Card 02 step 3 "pepper (bell pepper)"; card 08 step 5 "coriander (cilantro)", tip 3 "prawns (shrimp)". The list lines keep the UK names by decision. |
| 8 finish tips 01 / 06 | FIXED | Card 01 tip 1 "Tear the basil over just before serving so it stays bright green."; card 06 tip 2 "Lay the duck slices on top, skin up…". This new tip conflicts with step 4: see #2. |
| 9 vegan tip repeated | FIXED | Card 10 tip 1 is now "Cut the pumpkin into even chunks…". The vegan-paste tip is on card 11 only, and card 10's list line says "Vegan red curry paste". |
| 10 peeled prawn weight | FIXED | Card 08 tip 3: "…or use 340 g (12 oz) peeled". That is about 57% of 600 g, in the 50–60% meat yield; 340 g = 12.0 oz. |
| 11 "crunchy vegetables" | FIXED | Tagline "Golden tofu and tender vegetables, all plant-based."; step 4 "until just tender". |
| 12 potato / baby corn cut | ACCEPTED | The photos are unchanged (wedges, whole cobs); accepted at phone size. |
| 13 khao soi colour | ACCEPTED | Unchanged; filed as E182 and accepted for this post. |
| 14 drumstick end | ACCEPTED | Unchanged at 2x (torn, fibrous end); accepted at phone size. |
| 15 alt text peanuts | FIXED | Alt 04: "…with potato and roasted peanuts beside jasmine rice. Recipe card." |
| 16 brief duck cue | FIXED | Brief: "braised beef and duck: until no pink is left". See #6 for the allergen section of the brief. |
| 17 panang/massaman paste | FIXED | Caption: "Panang and massaman pastes often contain peanuts: check the label." |

## US conversions spot-checked (densities from tools/us_measures.py)
- red pepper strips 150 g / 92 = 1.63 cups vs 1⅔ (+2%) ✓
- broccoli 200 g / 91 = 2.20 cups vs 2¼ (+2%) ✓
- pumpkin seeds 15 g / 129 = 1.86 tbsp vs 2 tbsp (+7.5%, inside 8%) ✓
- bamboo shoots 100 g / 131 = 0.76 cup vs ¾ ✓
- jasmine rice 300 g / 185 = 1.62 cups vs 1⅔ (+3%) ✓
- chicken stock 500 g / 240 = 2.08 cups vs 2 (-4%) ✓
- soy sauce 30 g / 5.3 = 5.7 tsp vs 2 tbsp (+6%) ✓
- curry paste 60 g / 5 = 12 tsp = ¼ cup ✓
- brown sugar 9 g / 213 per cup = 2.0 tsp ✓
- potatoes 400 g / 150 = 2.67 = 2⅔ cups ✓; 300 g = 2 cups ✓
- peanuts 40 g / 146 = 13.2 tsp vs ¼ cup + 1 tsp ✓
- crispy shallots 15 g / 56 = 12.9 tsp vs ¼ cup + 1 tsp ✓
- green beans 100 g / 110 = 14.5 tbsp vs ¾ cup + 3 tbsp (15) ✓
- pineapple 150 g / 165 = 0.91 vs 0.94 cup ✓
- vegetable oil 54 g / 4.5 = 12 tsp = ¼ cup ✓; 28 g = 2 tbsp ✓
- weights: 500 g = 17.6 oz (1 lb 2 oz ✓), 600 g = 21.2 oz (1 lb 5 oz ✓), 400 g = 14.1 oz ✓, 340 g = 12.0 oz ✓, 250 g = 8.8 oz (8¾ ✓), 100 g = 3.5 oz ✓
- water 480 ml = 2.03 US cups ✓; 250 ml = 1.06 cups ✓

## Tools run
- `python tools/errors.py review`: I checked every id against every card. E48, E51, E61, E95, E100, E113 and E179 occur (findings above). E10, E12, E13, E30, E31, E41, E50, E149, E150 (accepted), E151, E153, E155, E157, E161, E165, E167, E168, E170, E174–E178, E180 and E181 are clear on this round.
- `python tools/photo_check.py post content/thaicurry.json`: 15 candidates. All are benign: rice-grain highlights, pineapple "eyes", a tofu crust, and spice flecks in the green sauce on the cover. No lone dark dots.
- 2x crops of every card photo. No tip gives a count. The list counts agree with the photos: 8 tomatoes and 8 grapes for 4 (2 each a bowl); 3 king prawns a bowl ≈ 150 g; 1 drumstick a bowl for 4; 1 lime slice; 1 lime wedge; peanut halves accepted.

## What I checked and found correct
- A. Slide text vs content: every list line, UK/US amount, step and tip on all 12 cards matches content/thaicurry.json word for word, including all the round-3 wording changes. Nothing is cut off or overlapping. Each card's number, title, tagline and photo belong together. The cover has 12, Thai Curries, Made Easy, Recipe Cards, the Easy / 25 min–1½ h / 12 Recipes badges, the swipe cue and the handle. The closing slide has all 12 in order, named as the shorts, with save, share, follow and the handle.
- B. Completeness: every listed ingredient is used in the method or is the garnish. Every method ingredient is listed (the water stays in the steps, E177 accepted). Every card has 5 steps, a heat or cue on each heating step, a time on each wait and a doneness cue for each protein. Serves 4 = "4 bowls". The garnishes in the photos match the lists, apart from #3 and #4.
- C. Quantities: the brief's formula holds on every card. Massaman takes 2 + 60 + 25 min, which fits the 1½ h badge. All 20 conversions are within 8%. Gram figures in steps and tips carry US measures (480 ml / 2 cups, 250 ml / 1 cup, 340 g / 12 oz, 2 cm / ¾ in).
- D. Safety: no gelatin, raw egg or alcohol. Chicken, pork, duck and drumsticks are cooked until no pink is left (drumsticks near the bone). Prawns are pink and opaque; sirloin is no longer pink. The khao soi frying step warns that it spits and drains the noodles. The caption carries the leftover-rice line. The one gap is the celery allergen (#1).
- E. Consistency: every flavour, garnish and tagline is different. Ingredient names match across cards ("coconut milk" in full in every step). UK spelling and en dashes are used throughout. The house style is the gold-rimmed shallow bowl with a rice dome (D40; khao soi has none by design). The cover shows the whole dish. There are no spoons, hands or text in any photo.
- F. Caption pack: the hook is 87 characters and honest. There are 5 lower-case hashtags. The flavour list matches the closing slide. All 4 tips agree with the cards. The allergen line is right for peanuts, eggs, gluten (4 cards), fish (10), crustaceans (2) and soy (2); only celery (#1) is missing. All 14 alt-text lines are 87–99 characters and describe the photos; the cards say "Recipe card." POSTING.md has the pick order and the AI label step, and works for a person posting by hand.
