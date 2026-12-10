# Independent review: friedchicken (2026-12-10, round 2)
Verdict: PASS
Checked: 13 slides, 11 cards, 108 ingredient lines, 18 US conversions spot-checked

precheck.json: verdict PASS, 0 fails, 4 warnings. Its content_sha256 (0aba79ca…3fa7f) equals the sha256 of
content/friedchicken.json. The 4 warnings are all in `accepted_warnings`, and the reasons hold. Card 04 has 3 celery sticks and
card 05 has 1 lemon wedge: both are listed, counted, used in step 5 and visible. Card 11 has 1 lime wedge, and step 5 dusts the last
peri-peri on top. The card 09 "hot sauce / panna cotta" warning comes from a dessert-only rule: the marinara is a warm dip served
beside the chicken. `pytest -q tests/`: 161 passed. `tools/validate.py`: 0 FAIL, 4 WARN (the same 4).
`photo_check.py post`: 17 candidates. All of them are herb flecks in the dips (03, 08), lime zest in the crema (11), spice
specks on the crust (06), or crust edges and glints (01, 02, 05, 10). There are no lone dark specks.
Garnishes cropped at 2x:
- Card 01: 2 thyme sprigs (list 2).
- Card 03: 3 pickle slices (list 3). The dill fronds were accepted in r1#11.
- Card 04: 3 celery sticks (list 3).
- Card 05: 1 lemon wedge.
- Card 08: yellow zest curls.
- Card 09: 1 basil sprig and grated parmesan.
- Card 11: 1 lime wedge.
Bone ends and drumstick knuckles show on 01, 02, 03, 05, 07, 10, 11 and the cover, which matches "Bone-in chicken pieces" (D76).
06, 08 and 09 look boneless, and 04 shows jointed wings.

| # | Severity | Error id | Slide / card | Field | Problem | Suggested fix |
|---|---|---|---|---|---|---|
| 1 | MINOR | E161, E155 | every card, frying step | "...; drain." | Every frying step now ends "drain", but none says where the food goes. Rule 4.1's own example is "drain on kitchen paper". This is the part of r1#3 that is still open. | Make it "drain on kitchen paper" on every card. If the line is too long, write it once in the card 01 tip. |
| 2 | MINOR | E187 | 01 / cover | badge "45–90 min, Incl. marinating" | The bone-in buttermilk cards (01, 03, 07, 11) start with a 30-minute chilled soak and coating. Then 16 half-pieces fry in a 3-litre pan, about 3 batches of 14 minutes plus recovery, which is about 50 minutes. The dip adds a few more. That is roughly 95–100 minutes, and card 07's 10-minute rest pushes it past 105. The bone-in change made frying longer than in round 1. | "45–105 min" or "Under 2 hours", or show hands-on time with a "+ 30 min soak" line (rule 3.6). |
| 3 | MINOR | E50, E167 | 04 / card 03; 03 / card 02; 12 / card 11 | tip 3 (air fryer) | Card 03's air-fryer tip ends "brush with cayenne oil". An air-fryer cook has no hot frying oil, and the card never says how much oil to use or whether to heat it. Cards 02, 03 and 11 also do not say to spray the cornflour or flour coating, while 01, 04, 05, 06, 08, 09 and 10 do. Unsprayed flour stays white and powdery. The tips are still worded four ways ("Air fryer: spray; ...", "Air-fry 25 minutes at ...", "Air-fry at ...", "Air fryer: spray the ...;"). This is the open part of r1#4 and r1#16. | Use one form everywhere: "Air fryer: spray; 200 °C (400 °F) 25 minutes, turning, to 75 °C (165 °F)." For card 03, add "...; brush with the cayenne in 60 ml (¼ cup) warm oil." |
| 4 | MINOR | E207 | 12 / card 11 Peri-Peri | dip: "Lime, zest and juice 1" into 150 g sour cream | A lime gives about 25–30 ml of juice, which is about 17–20 g per 100 g of sour cream. E207's guide is about 10 g per 100 g. The crema comes out thin and sharp, the same fault that r1#17 fixed on card 05. | Split it into "Lime zest 1" plus "Lime juice 15 g (1 tbsp)", or "Lime, zest and half the juice". |
| 5 | MINOR | E136 | 11 / card 10 Coconut | "Fine sea salt 3 g" under DIP & GARNISH | Step 1 seasons the flour with the salt, but the salt is listed only in the dip section, and the dip step (5) does not use it. A cook setting out the coating from the top list misses it, and a cook making the dip may stir it into the sweet chilli. | Move the salt into the base list. With 6 lines already there, merge "Plain (all-purpose) flour" and the salt into one line, or swap the salt with "Lime juice". |
| 6 | MINOR | NEW | 11 / card 10 Coconut | tip 2 | "If the coconut darkens too fast, lower the oil to 150 °C (300 °F)." For bone-in pieces at 150 °C, the 14 minutes in step 4 will usually not reach 75 °C at the bone, and the tip does not say to fry longer. Step 4 still says "75 °C at the bone", so it is safe if the cook reads it, but the tip on its own invites under-cooking. | "...lower the oil to 150 °C (300 °F) and fry a few minutes longer, to 75 °C (165 °F) at the bone." |
| 7 | MINOR | E50, E155 | 04 / card 03; 03 / card 02; 10 / card 09 | step 5 | Eight cards end "Plate for 4 people with the dip". Three do not. Card 03 never makes or serves the ranch in the method, because its 3 ingredients are mixed only in tip 2. Cards 02 and 09 make the dip but do not say to serve it ("Plate for 4 people; top with ..."). | Card 03 step 5: "...Plate for 4 people with the ranch; top with pickles." Move the ranch mixing into a step if it fits. Cards 02 and 09: "Plate for 4 people with the dip; top with ...". |
| 8 | MINOR | E13 | 03 / card 02 Korean | "Spring onions (scallions) 2", step 5 | No preparation is given. The photo shows thin sliced rings on top, but the list and step 5 say only "spring onions". | Step 5: "top with sesame and sliced spring onions." |
| 9 | MINOR | NEW | 02 / card 01 tip 1; cards 02, 03, 05, 07, 10, 11 | "Bone-in chicken pieces" | "Chop 8 thighs and drumsticks in half" can mean 8 of each, which is about 2.4 kg, or 8 in all. 1200 g fits 4 thighs plus 4 drumsticks. The other six bone-in cards never say what "pieces" are. The 14-minute time depends on half-pieces: a whole thigh fried for 14 minutes at 160 °C may not reach 75 °C. Step 4's thermometer cue protects the cook, so this is MINOR. | Card 01 tip 1: "Ask the butcher to chop 4 thighs and 4 drumsticks in half, through the bone." Optionally make the list line "Bone-in chicken pieces, halved" on every bone-in card. |
| 10 | MINOR | NEW | 08 / card 07 Garlic & Herb | tip 2 | "Make the aioli an hour ahead and chill it; the garlic mellows." Raw crushed garlic in mayonnaise gets stronger and sharper as it stands, not milder. | "Make the aioli an hour ahead and chill it so the garlic flavours it through." |
| 11 | MINOR | E108 | caption tip 2 vs 05 / card 04 | caption | "Bone-in pieces fry at 160 °C (325 °F) until 75 °C (165 °F) at the bone; boneless bites at 170 °C (340 °F) until no pink." Wings are bone-in, but card 04 fries them at 170 °C for 10 minutes. A reader of the caption would fry the wings at 160 °C. | "Bone-in pieces fry at 160 °C (325 °F), wings at 170 °C (340 °F), until 75 °C (165 °F) at the bone; boneless bites at 170 °C until no pink." Check that it stays under the line limit. |
| 12 | MINOR | NEW | 10 / card 09 Parmesan | "Passata (tomato purée)" | In the US, "tomato purée" is close to passata. In the UK, though, "tomato purée" is the concentrated paste in a tube. A UK cook who has no passata could read the bracket as a synonym and simmer 200 g of paste, which gives a thick, harsh dip. The bracket was a deliberate change. This finding is about how UK readers will read it, not about the change itself. | "Passata (strained tomatoes)". This is the US supermarket name and is unambiguous in both countries. |
| 13 | MINOR | E57 | 07 / card 06 Cajun Popcorn | tip 2 | "Cajun seasoning is often salty; taste a bite before adding more salt." The tip does not say what the salt goes onto or when. All 3 g of salt is already used in steps 1 and 2. | "Cajun seasoning is often salty; taste a cooked bite before sprinkling on more salt." |

## Follow-up of round 1 (reviews/friedchicken_2026-12-10.md)
| r1 # | Status | Evidence |
|---|---|---|
| 1 | FIXED | D76 (Albert) made cards 01, 02, 03, 05, 07, 10 and 11 "Bone-in chicken pieces", 1200 g, at 160 °C for 14 minutes to 75 °C (165 °F) at the bone. At 2x their photos show bone ends. 06, 08 and 09 stay boneless and look boneless. SOURCES.md now says the friedchicken_n run shows bone ends on those 7 cards and the cover. |
| 2 | FIXED | Every card's heating step reads "Heat the vegetable oil in a deep 3-litre pan, a third full at most, to N °C (N °F) on a thermometer". Card 01 tip 2 says "Never leave hot oil unattended, and let it cool fully before you move it." Caption tip 1 repeats the pan, the thermometer and the never-unattended rule. |
| 3 | PARTLY | Every frying step now says "until golden with no pink" (plus "75 °C (165 °F) at the bone" where there is bone) and ends "drain". "On kitchen paper" is still missing (#1). |
| 4 | PARTLY | Card 03 tip 3 now ends "to 75 °C (165 °F)", and the olive oil is gone. The tip still does not say to spray, and "brush with cayenne oil" gives no oil amount or heat for an air-fryer cook (#3). |
| 5 | FIXED | Card 06 step 2: "Mix the flour, most of the Cajun seasoning and the rest of the salt; toss the bites in it." |
| 6 | FIXED | Cards 02 and 04 step 1 say "cornflour (cornstarch)", and card 05 tip 1 says "cornflour (cornstarch)". Every flour line reads "Plain (all-purpose) flour". Card 09 has "Passata (tomato purée)" (see #12), and card 10 tip 1 explains desiccated coconut. |
| 7 | FIXED | Card 09 lists "Fine sea salt 3 g / ½ tsp", and step 5 reads "Simmer the passata, garlic and salt 10 minutes". Card 10 now seasons the flour with salt, though the salt is listed in the dip section (#5). |
| 8 | FIXED | Card 02 step 4: "Warm most of the gochujang with the honey in a small pan on low 1 minute". Card 04 step 4: "Melt the butter into the hot sauce in a small pan on low". |
| 9 | PARTLY | The badge now reads "45–90 min". Bone-in frying at 14 minutes a batch makes the longest cards about 95–105 minutes (#2). |
| 10 | FIXED | Every frying step says "Fry in batches N minutes, turning". |
| 11 | ACCEPTED | Photo details accepted by the maker. The dill fronds on card 03's pickles and its glaze-like look are unchanged. The card 07 aioli flecks are unchanged. |
| 12 | ACCEPTED | Accepted (bite size). Card 06 bites are now 3 cm (1¼ in), which is closer to the photo. |
| 13 | FIXED / ACCEPTED | Card 09 tip 1 is now "Grate the parmesan finely so it sticks to the crumbs." The rennet notes that the caption generator adds stay in the caption, as accepted. |
| 14 | FIXED | Card 06 tip 1 is now the bag tip, and card 11 tip 2 is the lime-squeeze finish. The oil-recovery advice appears only in caption tip 3. |
| 15 | FIXED | Cayenne 5 g / 2¾ tsp, capers 9 g / 1 tbsp, mayonnaise (03 and 04) 57 g / ¼ cup, cornflour (04) 36 g / ⅓ cup. Each is within 4% of tools/us_measures.py. |
| 16 | PARTLY | Every air-fryer tip now has a doneness cue (75 °C, or "until no pink" for boneless). The wording still varies four ways, and cards 02, 03 and 11 have no spray (#3). |
| 17 | FIXED | Card 05 now lists "Lemon juice 10 g / 2 tsp", and step 5 mixes "the mayonnaise and lemon juice". The same fault is still on card 11's lime crema (#4). |
| 18 | FIXED | Cards 03, 06 and 08 all read "Flat-leaf parsley, chopped". |

## US conversions spot-checked (densities from tools/us_measures.py; my own arithmetic)
- Chicken 1200 g = 42.3 oz = 2 lb 10.3 oz (2 lb 10 oz).
- Oil 1000 ml / 236.6 = 4.23 cups (4¼).
- Cornflour 36 g / 112 = 0.32 cup (⅓, 3.7%); 100 g = 0.89 cup (¾ + 2 tbsp = 0.875).
- Cayenne 5 g / 1.8 = 2.78 tsp (2¾).
- Hot sauce 100 g / 5.0 = 6.67 tbsp (¼ cup + 3 tbsp = 7, 5%).
- Fresh ginger 10 g / 2.0 = 5 tsp (1 tbsp + 2 tsp).
- Light soy 30 g / 5.3 = 1.89 tbsp (2 tbsp, 6%); 15 g = 2.83 tsp (2¾).
- Passata 200 g / 245 = 0.82 cup (¾ cup + 1 tbsp = 0.8125).
- Parmesan 60 g / 100 = 0.6 cup (½ + 2 tbsp = 0.625, 4%).
- Panko 80 g / 50 = 1.6 cups (1⅔, 4%).
- Sour cream 150 g / 230 = 0.65 cup (⅔); 100 g = 6.96 tbsp (¼ cup + 3 tbsp).
- Mayonnaise 57 g / 4.6 = 4.13 tbsp (¼ cup, 3%).
- Peri-peri 10 g / 2.7 = 3.7 tsp (1 tbsp + ¾ tsp).
- Lemon pepper 8 g / 2.5 = 3.2 tsp (1 tbsp, 6%).
- Greek yogurt 150 g / 245 = 0.61 cup (½ + 2 tbsp).
- Lime / lemon juice 10 g / 14 per tbsp = 2.14 tsp (2 tsp).
- Capers 9 g / 3.0 = 3 tsp (1 tbsp).
- Butter 40 g / 14.2 = 2.8 tbsp (3).
- Sizes: 3 cm = 1.18 in (1¼), 2 cm = 0.79 in (¾), 4 cm = 1.57 in (1½), 60 ml = ¼ cup.
- Temperatures: 160 °C = 320 °F (325), 170 °C = 338 °F (340), 150 °C = 302 °F (300), 200 °C = 392 °F (400), 190 °C = 374 °F (375), 75 °C = 167 °F (165, the USDA figure).

## What I checked and found correct
- **A. Slide text vs content.** I read all 13 slides line by line against content/friedchicken.json. Every ingredient line, UK and US amount, step and tip matches, with nothing cut off or overlapping. The numbers, titles, taglines and photos belong together. The cover shows 11, Fried Chicken, With Dips, Recipe Cards, the Easy / 45–90 min / 11 Recipes badges, the swipe cue and the handle. The closing grid shows the 11 cards in order, with names matching the caption list, plus the save, share and follow lines and the handle.
- **B. Completeness.** Every listed ingredient is used, apart from the card 03 ranch, which is made only in a tip (#7), and the card 10 salt placement (#5). Every card has 5 steps in a sensible order. Every frying step has a thermometer temperature, a time, a colour cue and a doneness cue, and every wait has a time. Every card serves 4 with "Plate for 4 people". Every card has 3 tips. The photos match their flavours, and the garnish counts match the lists.
- **C. Quantities.** The ratios are within the brief: 1200 g bone-in, 700 g boneless or 1000 g wings; 250 g buttermilk; 80–150 g flour; 1 l oil in a 3-litre pan. The 18 conversions above are all within 8%. The one ml figure in a step (60 ml) has its US measure.
- **D. Food safety.** Every frying step has the 3-litre pan, "a third full at most", a thermometer, batches and turning. Bone-in and wings cook to 75 °C (165 °F) at the bone, boneless to "golden with no pink", and every air-fryer tip has a doneness cue. Card 01 and the caption say never to leave hot oil unattended, and the Nashville oil is ladled into a heatproof bowl. Raw egg appears only in fried coatings, and the dips use shop mayonnaise. There is no alcohol, gelatin or enzyme fruit. The caption allergen line is complete and correct: milk 8, egg 10, gluten 10 (Buffalo correctly left out), celery, mustard, sesame and soy.
- **E. Consistency.** Every flavour, garnish and tagline is different, the spelling is UK throughout, and ingredient names are the same on every card. The photos follow the house style: cream seamless background, gold-rim plate and gold-rim dip bowl (D71). The cover shows the whole dish with no spoon or bite. No hands, utensils or text appear in any photo.
- **F. Caption pack.** The hook is 105 characters, names the dish and is honest. Caption tips 1, 3 and 4 agree with the cards; tip 2 is #11. There are 5 lower-case hashtags, and the flavour list matches the slides in order. The 13 alt-text lines are 79–99 characters, describe their photos with the counts right, and the card lines end "Recipe card.". POSTING.md has the AI-label step (E101), and its steps work for posting by hand.
