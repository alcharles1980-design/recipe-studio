# Independent review: dressings (2026-12-08, round 2)
Verdict: FAIL
Checked: 17 slides, 15 cards, 125 ingredient lines, 22 US conversions spot-checked

precheck.json: PASS. Its content_sha256 (33fca14c…477c) equals the sha256 of content/dressings.json, and its
caption_sha256 (17527c0e…dc60) equals the sha256 of content/dressings_caption.json. The only warning is E102, which the
content file accepts.

| # | Severity | Error id | Slide / card | Field | Problem | Suggested fix |
|---|---|---|---|---|---|---|
| 1 | BLOCKER | NEW | 13 / card 12 Miso | tip 2 | "Thaw frozen edamame in a sieve under cold running water." This tells the cook to eat frozen edamame without cooking them. After the frozen-sweetcorn listeria outbreak, the UK FSA, FSS and PHE advised that most frozen vegetables must be cooked before eating, including in salads, unless the pack says "ready to eat" (gov.uk, 3 Jul 2018). Listeria is most dangerous to pregnant and older people. | "Cook frozen edamame as the pack says (about 3 minutes in boiling water), then cool them under cold running water." |
| 2 | MAJOR | NEW | 14 / card 13 Raspberry | tip 1 | "Frozen raspberries work: thaw them first." The raspberries are blended raw. Frozen berries are a known source of hepatitis A and norovirus. Ireland's FSAI and safefood advise that frozen fruit not labelled ready-to-eat should be cooked before eating. The UK FSA has no explicit rule on fruit, but the card should not recommend eating them raw. | Drop the frozen option (e.g. "Taste a raspberry first: if they are tart, add a little more honey"), or "Frozen raspberries work: bring them to a simmer, then cool before blending." |
| 3 | MINOR | E186 | 10 / card 09 Lemon Herb | step 3 | "Shake hard 30 seconds, until thick and glossy." With only 1 tsp honey and no mustard, the lemon dressing will not hold a thick emulsion. This is the same problem r1 #13 fixed on Greek, which now says "until well mixed". | "...shake hard 30 seconds, until well mixed; shake again before using." |
| 4 | MINOR | E108, E186 | caption | tip 1 | "Shake vinaigrettes hard in a jar for 30 seconds so they turn thick and glossy." Card 14 Greek now says "until well mixed" (no emulsifier), and card 13 Raspberry is blended, not shaken. | "Shake vinaigrettes hard in a jar for 30 seconds; a little mustard or honey makes them thick and glossy." |
| 5 | MINOR | E56, E60 | 02 / card 01 French | tip 3 vs photo | Tip 3 says "Snip a few chives over the lettuce". At 2x the photo shows 3 long, whole chive stalks laid across the leaves, not snipped pieces. The shallot also shows as large crescent slivers, not "very finely chopped" (step 1). | Tip 3: "Lay a few whole chives across the lettuce to serve." Accept the shallot at phone size. |
| 6 | MINOR | E48 | 16 / card 15 Avocado Lime; 07 / card 06 Blue Cheese | step 3 / tip 2 vs step 5, tip 3 | On 15, step 3 says "add a splash more water to make it pour", but step 5 and tip 3 spoon it on thickly "like a dip". On 06, tip 2 says to loosen it "if it is too thick to pour", but step 4 spoons it. | 15 step 3: "...add a splash more water if it is too thick." 06 tip 2: "...if it is too thick to spoon." |
| 7 | MINOR | E31, NEW | 10 / card 09 Lemon Herb | list vs To serve | "Unwaxed lemons 2", and step 1 juices both, but "Lemon wedges" is also listed to serve. A cook who buys 2 lemons has none left for the wedge. | "Unwaxed lemons 3", step 1: "Finely zest 1 lemon, then juice 2 (about 60 ml / ¼ cup); cut the third into wedges." Or add "(1 more lemon)" to the wedges line. |
| 8 | MINOR | NEW | 05 / card 04 Caesar | list + tip 1 | Tip 1 says "Made with mayonnaise, so there is no raw egg to worry about." That is only true of shop-bought mayonnaise, which uses pasteurised egg (D51). Homemade mayonnaise is raw egg. The list says just "Mayonnaise". | List: "Shop-bought mayonnaise". Tip 1: "Shop-bought mayonnaise uses pasteurised egg, so there is no raw egg to worry about." |
| 9 | MINOR | NEW | caption | allergen line | The sulphite line names only wine vinegars and balsamic. Most Dijon mustards contain sulphites (potassium metabisulphite), and Dijon is used on cards 01, 02, 03 and 13, so Honey Mustard is missing from the line. Gherkins (card 07) and bottled lemon juice can contain them too. Separately, some white miso is made with barley (gluten), and Miso is not in the gluten list. The closing "check the labels" softens both. | Add "Dijon mustard and gherkins can contain sulphites (Honey Mustard, Thousand Island)", and "some miso contains barley: check the label (Miso)". |
| 10 | MINOR | E113 | dishes/dressings.md | brief vs cards | The brief still says "fish in Caesar (anchovy, Worcestershire)", but Worcestershire was dropped. The flavour table says 06 is an "iceberg wedge", but the card says "Iceberg lettuce, torn". | Update the brief: "fish in Caesar (anchovy)" and "torn iceberg + blue cheese + chives". |

## Follow-up of round 1 (reviews/dressings_2026-12-08.md)
| r1 # | Status | Evidence |
|---|---|---|
| 1 storage 01 / 11 | FIXED | Step 5 on 01 and 11 now says "up to 5 days". The brief's "Cards round down" line lists shallot or fresh ginger (01, 11) at 5 days. |
| 2 extra virgin tip | FIXED | 01 tip 2 now reads "Light olive oil keeps it mellow; extra virgin gives a fruitier, stronger taste." Nothing contradicts it now. |
| 3 Caesar water | FIXED | The list has "Cold water 20 g / 1 tbsp + 1 tsp", and step 3 says "Stir in the cold water a little at a time". Worcestershire is gone from the list and the steps. |
| 4 tamari | FIXED | 11 tip 2: "use a tamari labelled gluten-free". |
| 5 carrot | FIXED | The list says "Carrot, in matchsticks", step 4 says "carrot matchsticks" and tip 3 is a matchstick tip. The photo shows matchsticks. |
| 6 feta | FIXED | The list says "Feta cheese, cubed", step 4 says "feta cubes" and tip 3 says "chunky cubes". The photo shows 4–5 cubes. |
| 7 Caesar streaks | ACCEPTED | Accepted by the maker. The streaks are still visible at 2x. |
| 8 Ranch salad | FIXED | The list now says "Iceberg lettuce, chopped" and "Cucumber, sliced", which matches the thick rounds and crinkly leaves in the photo. |
| 9 little gem frilly | ACCEPTED | Accepted by the maker. |
| 10 fennel / lemon | PARTLY | The names are now one: "Fennel, shaved" and "Lemon wedges", which match the wedge in the photo, and tip 3 adds "(arugula)". Still open: no step builds the salad (only tip 3 does). Tip 3's wording "fennel shaved with a peeler" is awkward. The fennel still reads as leek or spring onion at 2x. |
| 11 olives | FIXED | "Black olives, pitted" matches the round black olives. |
| 12 balsamic glaze | ACCEPTED | Accepted by the maker. |
| 13 Greek emulsion / jar | FIXED | Step 1 says "into a jar", step 2 "Add the vinegar…" and step 3 "until well mixed". The same problem is now on card 09 (new #3). |
| 14 odd grams | FIXED | Raspberries 120 g, lemon juice (10) 60 g, oils 80 g on 11, 12 and 13. The US amounts were re-checked below. |
| 15 drizzle vs spoon | FIXED | Step 5 on 05, 12 and 15 now says "Spoon over the salad". |
| 16 US names | FIXED | 06 step 1 has "(sour cream)", 09 tip 3 has "(arugula)" and 15 step 4 has "(corn)". |
| 17 brief vs cards | PARTLY | Avocado Lime has no garlic, 01 is "soft lettuce" and the storage figures are settled in one place. Still stale: "Worcestershire" and "iceberg wedge" (new #10). |
| 18 caption tips 1 / 4 | FIXED | Tip 4 now says "from 1 day to 2 weeks", and tip 1 no longer claims mustard or honey. Tip 1 still says every vinaigrette turns "thick and glossy" (new #4). |
| 19 allergen line | FIXED | The rennet note now names feta, blue cheese and goat's cheese, and sulphites are added for the wine vinegars and balsamic. Dijon is still missing (new #9). |
| 20 cover alt text | FIXED | It names goat's cheese and is 99 characters. |
| 21 cover time | FIXED | The badge reads "5–35 min / Creamy ones chill". |
| 22 repeated salads | ACCEPTED | D48; accepted by the maker. |
| 23 dots on 15 | ACCEPTED | Accepted by the maker. The speck sheet shows the same faint dots, hardly visible at phone size. |

Follow-up counts: FIXED 16, PARTLY 2, NOT FIXED 0, ACCEPTED 5.

## What I checked and found correct
- A (slide text vs content): I read all 17 slides line by line against content/dressings.json. Every ingredient line, UK/US amount, step and tip matches, and nothing is cut off or overlapping. Number, title, tagline and photo belong together on every card. The cover has 15, "Recipe Cards", Easy / 5–35 min / 15 Recipes, the swipe cue and the handle. The closing grid shows the 15 short names in card order, the same as the caption list.
- B (completeness): every base ingredient is used in its method, and every item the method uses is listed (Caesar water fixed). Each card has 5 ordered steps, every wait has a time, and there is no heating. The To serve lists match the photos: 01 lettuce and chives, 02 rocket and tomato, 03 gem and apple, 04 romaine, croutons and shavings, 05 iceberg, cucumber and tomato, 06 iceberg, crumbs and chives, 07 iceberg and wedges, 08 gem, cucumber and radish, 09 rocket, fennel and wedge, 10 kale, chickpeas and pomegranate, 11 cabbage, carrot and sesame, 12 spinach, cucumber and edamame, 13 spinach, raspberries and goat's cheese, 14 tomato, cucumber, feta and olives, 15 romaine, corn and tomato. The dark dots on 03 are wholegrain mustard seeds.
- C (quantities): each card makes about 215–315 ml. Oil to acid by volume is French 3:1, Balsamic 2.9:1, Honey Mustard 3.3:1, Lemon Herb 2.5:1 and Greek 2.5:1. I checked 22 US amounts against tools/us_measures.py and all are within 6%: olive oil 165 g = 0.76 cup, 150 g = 0.69 cup (⅔), 135 g = 0.625 cup, light olive oil 80 g = 5.9 tbsp; balsamic 70 g = 13.2 tsp; mayonnaise 150 g = 10.9 tbsp, 100 g = 7.2 tbsp, 50 g = 3.6 tbsp, 60 g = 13 tsp; parmesan 40 g = 6.4 tbsp; cold water 20 g = 1.35 tbsp and 75 g = 0.32 cup; tahini 90 g = 6 tbsp; lemon juice 60 g = 4.3 tbsp and 20 g = 1.4 tbsp; vegetable oil 80 g = 17.8 tsp; sesame oil 30 g = 6.7 tsp; soy 45 g = 8.5 tsp; miso 60 g = 10.5 tsp; raspberries 120 g = 1 cup; gherkins 40 g = 13.4 tsp; honey 40 g = 1.9 tbsp. The only amounts inside steps or tips (60 ml milk, 60 ml lemon juice) carry their US measures.
- D (safety): there is no raw egg (but see #8), no alcohol and no gelatin. The storage times follow the brief: 2 weeks for 02 and 03, 1 week for 12, 5 days for 01 and 11, 3–4 days for 09, 10, 13 and 14, 3 days for the dairy and mayonnaise cards, and 1 day for 15. The open safety issues are the uncooked frozen produce in #1 and #2.
- E (consistency): there are no repeated flavours, all 15 taglines differ, the spelling is UK and the names are the same across cards. US names are given where needed. The house style holds: ivory background, gold-rim plate, small salad with a glass jug. There are no spoons, hands or text in any photo. The cover salad is whole and untouched (R23 placeholder, D52).
- F (caption pack): the hook names the dish and is under 125 characters. There are 5 lower-case hashtags (E102 accepted). The flavour list matches the slides, and the milk, egg, gluten, fish, mustard, sesame and soy lists match the cards. All 17 alt-text lines are 99 characters or fewer, and each card says "Recipe card.". POSTING.md has the AI label step and a pick order that works by hand.
