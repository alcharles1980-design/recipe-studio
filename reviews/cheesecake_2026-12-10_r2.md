# Independent review: cheesecake (2026-12-10, round 2)
Verdict: FAIL
Checked: 11 slides, 9 cards, 74 ingredient lines, 15 US conversions spot-checked

Precheck: slides/cheesecake/precheck.json says PASS, 0 fails. Its content_sha256 573f4b64...3ae9 equals the sha256 of
content/cheesecake.json. Its caption_sha256 c7956583...b7cd equals the sha256 of content/cheesecake_caption.json.
`python -m pytest -q tests/` gives 162 passed. Every slide's text matches the content file line by line. Nothing is cut off or overlapping.

| # | Severity | Error id | Slide / card | Field | Problem | Suggested fix |
|---|---|---|---|---|---|---|
| 1 | MAJOR | E214, NEW | 08 / card 07 Speculoos; tools/us_measures.py `fill` | Speculoos biscuits, US | The fix for r1#6 did not reach the post. The content file and the slide still show "2½ cups" (crumb volume). jobs/build_cheesecake_content.py line 96 has 'about 32', but `us_measures.py fill` rewrites every US cell from density with no exception. It overwrote the hand-set count, and precheck PASSED because it checks against the same density. A US cook still cannot tell how many biscuits to buy or set aside whole. | Let `fill` keep a hand-set US value (for example a `keep_us` marker or a count unit for 'speculoos biscuits'), with a test. Regenerate so the line reads "about 32". Add a precheck rule: a list whose method says "set aside N whole" must not use a cup measure. |
| 2 | MINOR | E60, E65 | 06 / card 05 Vanilla Berry | Raspberries 50 g vs photo | At 2x the photo shows 2 raspberries and 2 blueberries a slice. Raspberries weigh about 4-5 g each, so 2 a slice × 10 = about 90 g, but the list now gives 50 g (1 a slice). Cutting the raspberries from 100 g to 50 g made this mismatch. The blueberries now match (30 g = 2 a slice). | Put raspberries back to 100 g (¾ cup + 1 tbsp), or say "1–2 raspberries" and accept. |
| 3 | MINOR | E50 | 04 / card 03 Japanese; 07 / card 06 Chocolate | Cooling step | Both cards say "cool ... in the oven, door ajar" without "Oven off", which every other baked card says. A literal reader leaves the oven on. | Card 03 step 5: "When risen and set, turn the oven off; cool 30 minutes, door ajar...". Card 06 step 4: "...slight wobble. Oven off; cool 1 hour, door ajar." |
| 4 | MINOR | E13, E56 | 07 / card 06 Chocolate | Step 5 "top with shavings" | The method never says the shavings are the 20 g of chocolate left after melting 150 g of 170 g, or how to make them. The photo shows large flat shards. | "...top with the last 20 g (¾ oz) chocolate, shaved with a peeler." |
| 5 | MINOR | E56 | 05 / card 04 Italian Ricotta | Tip 3 vs photo | The photo shows thin julienne strands (a zester or channel knife). A vegetable peeler gives wide flat strips. | "Cut the zest into thin curls with a zester, or peel strips and slice them thinly." |
| 6 | MINOR | E155 | 04 / card 03 Japanese | Step 2 | Still no pan or bowl for melting the cream cheese, milk and butter (r1#9, partly fixed). | "Melt ... in a pan on low until smooth..." |
| 7 | MINOR | E176 | 08 / card 07 Speculoos | Icing sugar US | "⅔ cup + 2 tsp" has a fiddly tail. ¾ cup (85 g) is 6% off and inside the 8% tolerance. | Use "¾ cup" if the tool allows, or accept. |
| 8 | MINOR | E108, E213 | caption.txt intro | Tin | "Each one fills a 20 cm (8 in) tin" while every card (D79) says springform. | "...fills a 20 cm (8 in) springform and serves 10." |
| 9 | MINOR | NEW | POSTING.md line 3 | Grammar | "cannot publish a 11-slide" should be "an 11-slide". | Fix the template in precheck/caption writer. |

## Follow-up of round 1 (reviews/cheesecake_2026-12-10.md)
| r1 # | Status | Evidence |
|---|---|---|
| 1 | FIXED | Card 08 salted caramel sauce 150 g = "⅓ cup + 2 tbsp" (7.33 tbsp; 150 / 20.5 = 7.3) |
| 2 | FIXED | Card 09 lemon curd 150 g = "½ cup" (7.5 tbsp, 6.7% off) |
| 3 | FIXED | us_measures handles 'tbsp' rows; tests/test_us_measures.py::test_tbsp_density_rows_E212 passes |
| 4 | FIXED | All 9 step 1s name a 20 cm (8 in) springform |
| 5 | FIXED | "Digestives or grahams", "Choc digestives/grahams", "Double (heavy) cream" (no fat %; not re-raised) |
| 6 | NOT FIXED | Slide 08 and the content file still say "2½ cups"; `fill` overwrote 'about 32' (new row 1) |
| 7 | FIXED | Card 06 step 2: "Melt 150 g (5¼ oz) of the chocolate, chopped, over simmering water" |
| 8 | FIXED | Card 06 tip 1: "Add the melted chocolate just warm, not hot, so the filling stays smooth." |
| 9 | PARTLY | Card 03: "until smooth; cool 5 minutes, just warm; add the yolks" added; still no pan (row 6) |
| 10 | FIXED | Card 03 list "Cornflour (cornstarch)" |
| 11 | ACCEPTED | Japanese photo bottom edge still crumbly at 2x; reads as a browned base at phone size |
| 12 | FIXED | "Orange, zest only"; step 2 half the zest grated, step 5 the rest peeled into curls |
| 13 | PARTLY | Blueberries 30 g now match 2 a slice; raspberries cut to 50 g no longer match the photo's 2 a slice (row 2) |
| 14 | FIXED | Card 05 base lines now under "Base & topping" |
| 15 | ACCEPTED | Tip 1 still names Biscoff (D78 "Biscoff-style") |
| 16 | FIXED | Card 07 step 4: "Microwave the rest of the spread 20 seconds" |
| 17 | FIXED | Card 08 list "Salted caramel sauce", matching the tip |
| 18 | FIXED | "⅔ cup packed" (150 / 213 = 0.70) |
| 19 | FIXED | Card 09: 100 g (¼ cup + 1 tbsp) swirled in, the other 50 g (2½ tbsp) on top |
| 20 | ACCEPTED | Photo rosette; step 5 says "spoon ... on top in a swirl" |
| 21 | FIXED | Caption tip 2: "Bake the classic styles until set with a slight wobble..." |
| 22 | FIXED | Card 02 tip 2: "use British Lion eggs, or pasteurised eggs outside the UK" |
| 23 | ACCEPTED | photo_check still flags 02's dots (1050,427 / 688,519 / 735,460); burnt flecks, faint at phone size |

Follow-up counts: FIXED 16, PARTLY 2, NOT FIXED 1, ACCEPTED 4.

## US conversions spot-checked by my own arithmetic (densities from tools/us_measures.py)
- Cream cheese 500 g ÷ 227 = 2.20 cups -> 2¼ OK
- Speculoos spread 250 g ÷ 258 = 0.97 -> 1 cup OK
- Speculoos biscuits 250 g -> 2½ cups: crumb volume for whole biscuits, WRONG kind of measure (row 1)
- Icing sugar 80 g ÷ 113 = 0.708 -> ⅔ cup + 2 tsp (0.708) exact, fiddly (row 7)
- Double cream 250 g ÷ 238 = 1.05 -> 1 cup OK
- Butter 80 g ÷ 227 = 0.35 -> ⅓ cup OK; 50 g = 3.5 tbsp OK
- Raspberries 50 g ÷ 123 = 0.41 cup = 6.5 tbsp -> ⅓ cup + 1 tbsp (6.33) OK
- Blueberries 30 g ÷ 148 = 3.24 tbsp -> 3 tbsp OK (7%)
- Light brown sugar 150 g ÷ 213 = 0.70 -> ⅔ cup packed OK
- Caster sugar 120 g ÷ 200 = 0.60 -> ½ cup + 2 tbsp (0.625) OK
- Salted caramel 150 g ÷ 20.5 = 7.3 tbsp -> ⅓ cup + 2 tbsp OK
- Lemon curd 100 g ÷ 20 = 5 tbsp -> ¼ cup + 1 tbsp OK; 50 g = 2½ tbsp OK
- Lemon juice 10 g ÷ 14 per tbsp = 2.1 tsp -> 2 tsp OK
- Fine sea salt 1.5 g ÷ 6 = ¼ tsp OK
- Choc digestives 180 g ÷ 99 = 1.82 -> 1¾ cups OK; chocolate 150 g = 5.29 oz -> 5¼ oz OK

## What I checked and found correct
- A. Slide text vs content: all 9 cards match the file (ingredients, UK and US, steps, tips), with nothing truncated. Numbers, titles, taglines and photos belong together. The cover has 9, Recipe Cards, the Easy / 30 min / 9 Recipes badges, the swipe cue and the handle. The closing slide has 9 names in order, matching the cards, with save, share, follow and the handle.
- B. Completeness: every listed ingredient is used and every used one is listed (except row 4's unstated source of the shavings). Each card has five steps in order. Every bake has °C / fan / °F and a doneness cue, and every wait has a time. Each card serves 10 and is cut into 10. The Quick Tips are not repeated across cards. Toppings match the flavour table (row 2 aside).
- C. Quantities: inside the brief's formulas. Gram figures inside steps (150 g chocolate, 100 g / 50 g curd) carry US measures. US amounts are within 8%, apart from row 1.
- D. Safety: no gelatin, enzyme fruit or alcohol. Baked eggs at 160-220 °C for 35-70 minutes. The no-bake cards use no eggs. The Basque soft centre is covered for UK and other readers.
- E. Consistency and house style: UK spelling; same names across cards; 9 different styles and taglines. Cream seamless background, gold-rim plate, one slice each, no extra objects. The cover is a whole uncut cheesecake with no spoon and no bite. Speck candidates are air holes, ricotta grain, spice in the speculoos filling and Basque burnt flecks: no new lone dark dots.
- F. Caption pack: the hook names the dish (102 chars). The tips agree with the cards. The allergen line is right (milk and gluten on all; eggs on the 7 baked styles; soy for chocolate and speculoos; caffeine for chocolate). There are 5 lower-case hashtags and the flavour list matches the slides. There are 11 alt-text lines of 100 characters or fewer, matching the photos. POSTING.md has the AI-label step.
