# Independent review: cheesecake (2026-12-10)
Verdict: FAIL
Checked: 11 slides, 9 cards, 74 ingredient lines, 14 US conversions spot-checked

Precheck: slides/cheesecake/precheck.json says PASS, 0 fails; content_sha256 025a34b7...7924 equals the sha256 of
content/cheesecake.json. Slide text matches the content file line by line on all 9 cards (nothing cut off or overlapping).

| # | Severity | Error id | Slide / card | Field | Problem | Suggested fix |
|---|---|---|---|---|---|---|
| 1 | BLOCKER | E135, NEW | 09 / card 08 Salted Caramel | Thick caramel sauce, US | 150 g shows "7⅓ cups". The tool's own density (caramel 20.5 g a tbsp) gives 150 / 20.5 = 7.3 tbsp, about ½ cup. The figure is 16 times too much. | Change it to "½ cup" (7.3 tbsp, 9% off) or "7 tbsp"; fix the tool (row 3) and regenerate. |
| 2 | BLOCKER | E135, NEW | 10 / card 09 Lemon Swirl | Lemon curd, US | 150 g shows "7½ cups". At 20 g a tbsp that is 7½ tbsp, about ½ cup (6% off). Also 16 times too much. | Change it to "½ cup"; regenerate after the tool fix. |
| 3 | MAJOR | E135, NEW | tools/us_measures.py; tools/validate.py | US conversion code | The new density rows `('lemon curd', ('tbsp', 20))` and `('caramel sauce', ('tbsp', 20.5))` hit `tsp = g / rule[1] if rule[0] == 'tsp' else g / rule[1] * TSP_PER_CUP`, which reads any non-tsp rule as grams a cup. The error check measures against the same wrong density and reports 0-0.2% error, so precheck PASSED with two 16x errors. | Handle 'tbsp' rules (g / rule[1] * 3 tsp), or store them as cups (curd 320 g/cup, caramel 328 g/cup). Add a test for each unit kind and a range check (for example, under 1 g/ml or over 2 g/ml for a cup rule = FAIL). |
| 4 | MAJOR | NEW | all 9 cards, step 1 | Tin | D79 and the dish brief say a 20 cm **springform** tin, but every card only says "a lined 20 cm (8 in) tin". A cook with a fixed-base cake tin cannot lift out a baked crumb-base cheesecake. On card 03, wrapping the tin in foil only makes sense for a springform. | Write "a lined 20 cm (8 in) springform tin" on every card (or "loose-based"). |
| 5 | MAJOR | E149, E15 | cards 01, 04, 05, 06, 08, 09 (digestives); 02, 05, 07 (double cream) | Ingredient names | "Digestives, crushed", "Choc digestives, crushed" and "Double cream" have no US names, though the cards carry US measures. Earlier posts give the US name and fat % ("Heavy cream (35%)"). | "Digestives (graham crackers), crushed", "Chocolate digestives (chocolate graham crackers)", "Double (heavy) cream" with a fat % as in earlier posts. |
| 6 | MAJOR | NEW (E31-like) | 08 / card 07 Speculoos | Speculoos biscuits 250 g = "2½ cups" | The US measure is a crumb volume (99 g a cup), but 10 biscuits must stay whole for the top and the rest are crushed later. A US cook cannot measure whole biscuits in cups and does not know how many to buy or keep back. | Give a count: "Speculoos biscuits, 250 g (about 32)". In the US column: "about 32 biscuits". |
| 7 | MINOR | E52, E13 | 07 / card 06 Chocolate | Step 2 | "Melt 150 g (5¼ oz) of the chocolate" gives no gentle method and no "chopped". | "Chop the chocolate; melt 150 g (5¼ oz) over barely simmering water, or in 20-second bursts in the microwave; cool 10 minutes." |
| 8 | MINOR | E210 | 07 / card 06 Chocolate | Tip 1 | "Cool the melted chocolate so it does not cook the eggs or seize": cooling does not stop seizing. Chocolate cooled too far, or put into cold cheese, sets in flecks. The eggs go in after the chocolate is mixed in. | "Cool the chocolate until just warm, and have the cream cheese at room temperature, so it blends in smoothly." |
| 9 | MINOR | E41, E161 | 04 / card 03 Japanese Soufflé | Step 2 | "Melt the cream cheese, milk and butter on low" gives no pan or bowl, no cue ("until smooth"), and no cooling before the yolks go in. Yolks whisked into a hot mixture can scramble. | "...in a pan on low until smooth; cool 5 minutes, then whisk in the yolks..." |
| 10 | MINOR | E12, E149 | 04 / card 03 | Cornflour line | The list says "Cornflour", but the method says "cornflour (cornstarch)". The US name belongs on the list line. | List: "Cornflour (cornstarch)"; method: "cornflour". |
| 11 | MINOR | NEW | 04 / card 03 photo (03_japanese.jpg) | Photo | At 2x, the base edit (D80) left a thin golden bottom layer with a crumbly, scalloped edge. On the phone it still reads as a thin biscuit base, which this recipe does not have. Acceptable at phone size, but worth noting. | Accept, or do one more edit that smooths the bottom into a plain browned skin. |
| 12 | MINOR | E13 | 05 / card 04 Italian Ricotta | Orange line, steps 2 and 5 | "Orange 1" does not say zest only. Step 2 uses "half the orange zest" and step 5 "curls of the rest", but it never says to grate half and peel curls from the other half. | List "Orange, zest only"; step 2 "half the orange zest, finely grated"; step 5 "curls peeled from the rest". |
| 13 | MINOR | E60, E65 | 06 / card 05 Vanilla Berry | Photo vs topping | 100 g blueberries ÷ 10 = about 10 g, 6-7 blueberries a slice, but the photo shows 2 (the 2 raspberries do match 10 g). | Cut the blueberries to about 30-40 g, or accept. |
| 14 | MINOR | NEW | 06 / card 05 | List layout | The biscuit base (digestives, butter) sits in the main filling list. The other cards with a base put it under a "Base" heading. | Move the two lines under a "Base" heading (the sub-list then reads "Base" and "Topping"). |
| 15 | MINOR | E175 | 08 / card 07 Speculoos | Tip 1 | "Biscoff is the best-known brand" names a brand. D78 says "Biscoff-style", which is not an OK for the card. | Ask Albert, or write "Speculoos is a spiced caramel biscuit, sold in most supermarkets." |
| 16 | MINOR | E155 | 08 / card 07 | Step 4 | "Warm the rest of the spread 20 seconds" names no appliance or bowl. | "Microwave the rest of the spread in a bowl for 20 seconds..." |
| 17 | MINOR | E12 | 09 / card 08 Salted Caramel | List vs tip | The list says "Thick caramel sauce" and the tip says "thick, shop-bought salted caramel", while the card is "Salted Caramel". | List "Thick salted caramel sauce". |
| 18 | MINOR | NEW | 09 / card 08 | Light brown sugar, US | "⅔ cup" without "packed". The cookie post's rule (r2#6) measures brown sugar packed, but the new density key 'light brown sugar' was added without the 'packed' flag. Loosely spooned brown sugar weighs less. | Add 'packed' to the key (line 48) and regenerate: "⅔ cup packed". |
| 19 | MINOR | E153 | 10 / card 09 Lemon Swirl | Steps 3 and 5 | "Swirl in most of the curd" and "the rest" give no split of the 150 g. | "Swirl in 100 g (⅓ cup) of the curd ... swirl the remaining 50 g (3 tbsp) on top." |
| 20 | MINOR | E56 | 10 / card 09 photo | Photo vs step 5 | The photo shows the whole top coated yellow plus a tall piped rosette of curd. The method only says "swirl the rest on top", and lemon curd does not hold a piped shape like that. | Accept, or change step 5 to "spread a thin layer on top" (the rosette stays a small mismatch). |
| 21 | MINOR | E108 | caption.txt | Tip 2 | "Bake until set at the edge with a slight wobble..., then cool in the oven with the door ajar" does not fit Basque (loose wobble; cools in the tin out of the oven). | "For the classic baked styles, bake until..." |
| 22 | MINOR | NEW | 03 / card 02 Basque | Tip 2 and egg line | The safety cue "British Lion eggs" means nothing to the US readers the card also serves (US measures). | Add "(or pasteurised eggs outside the UK)" to the tip. |
| 23 | MINOR | E132 | 03 / card 02 photo (02_basque.jpg) | Cut face | photo_check flags a few small dark dots on the creamy cut face (02 1050,427; 02 688,519; 02 735,460). Basque has no vanilla. They are hardly visible at phone size. | Accept, or retouch the 2-3 dots. |

## Follow-up of earlier rounds
None: this is round 1 (no earlier reviews/cheesecake_*.md).

## US conversions spot-checked by my own arithmetic (densities from tools/us_measures.py)
- Cream cheese 600 g ÷ 227 = 2.64 cups -> 2⅔ OK
- Caster sugar 180 g ÷ 200 = 0.90 cup -> ¾ cup + 2 tbsp (0.875) OK
- Double cream 300 g ÷ 240 = 1.25 -> 1¼ cups OK
- Ricotta 600 g ÷ 246 = 2.44 -> 2½ cups OK (2.5%)
- Icing sugar 100 g ÷ 113 = 0.885 -> ¾ cup + 2 tbsp (0.875) OK
- Butter 90 g ÷ 14.2 g/tbsp = 6.3 tbsp -> ⅓ cup + 1 tbsp (6.33) OK
- Milk 100 g ÷ 245 = 0.41 cup -> ⅓ cup + 1 tbsp (0.396) OK
- Chocolate 170 g = 6.0 oz OK; 150 g = 5.29 oz -> 5¼ oz OK
- Choc digestives 180 g ÷ 99 = 1.82 -> 1¾ cups OK
- Raspberries 100 g -> ¾ cup + 1 tbsp OK
- Cornflour 20 g ÷ 112 × 16 = 2.86 tbsp -> 3 tbsp OK (5%)
- Lemon curd 150 g ÷ 20 = 7.5 **tbsp**, shown as 7½ **cups**: WRONG (row 2)
- Caramel 150 g ÷ 20.5 = 7.3 **tbsp**, shown as 7⅓ **cups**: WRONG (row 1)
- Light brown sugar 150 g ÷ 213 = 0.70 -> ⅔ cup, amount right but "packed" missing (row 18)

## What I checked and found correct
- A. Slide text vs content: every ingredient, quantity, step and tip on all 9 cards matches the file. Nothing is truncated. Card numbers, titles, taglines and photos belong together. The cover has 9 / Recipe Cards / Easy, 30 min, 9 Recipes badges, a swipe cue and the handle. The closing slide has all 9 names in order, matching the cards, with save, share, follow and the handle.
- B. Completeness: every listed ingredient is used and every used ingredient is listed (except rows 6, 12 and 19, where the detail is missing). Each card has five steps in order, a temperature in °C/fan/°F for every bake, and a time for every wait. Each card serves 10 and is cut into 10. Each has three Quick Tips with none repeated across cards. Photos match their flavours. Basque shows no base.
- C. Quantities: ratios are inside the dish brief's formulas. Portions are about 145 g a slice (New York). The card 03 portion is explained by the accepted counted eggs. Every gram figure inside a step (150 g chocolate) has its US measure. The US amounts are right apart from rows 1, 2 and 18.
- D. Safety: no gelatin, enzyme fruit or alcohol other than vanilla extract. Baked eggs reach 160-220 °C for 35-70 minutes. The no-bake cards use no eggs. Basque's soft centre is covered by the British Lion line (see row 22 for US readers).
- E. Consistency and house style: UK spelling throughout. All 9 styles and taglines are different. Photos use the cream seamless background, a gold-rim plate, one slice and no extra objects. The cover shows a whole uncut cheesecake, no spoon and no bite. At 2x the speculoos biscuit carries a generic pattern with no brand logo or text.
- F. Caption pack: the hook names the dish (104 characters). The allergen line is right (milk and gluten on all; eggs on the 7 baked styles; soy for chocolate and speculoos; caffeine for chocolate). There are 5 lower-case hashtags. The flavour list matches the slide names and order. There are 11 alt-text lines, each 100 characters or fewer, and each matches its photo. POSTING.md has the AI-label step, and its steps work by hand.
