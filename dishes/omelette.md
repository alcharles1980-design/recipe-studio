# Dish brief: 12 omelettes (post 4)

Decisions: D27 (folded on the gold-rim plate), D28 (these 12), D29 (eggs just set, no liquid egg), D30 ("Omelette",
one 3-egg omelette per card, serves 1). Albert, 8 Dec 2026 00:49.

## What it is
Twelve filled omelettes, each one 3-egg omelette for one person, made the same way: beat the eggs with salt, melt
butter in a 20 cm (8 in) non-stick pan over a medium-low heat, stir the eggs briefly so small curds form, then leave
them to set into a smooth disc until no liquid egg is left; add the filling to one half, fold, slide onto the plate.
Fillings that need cooking (mushrooms, spinach, peppers, onion, chorizo, bacon, asparagus) are cooked first in the same
pan and set aside; cheese goes on just before the fold so it melts in the fold.

## Serving form for the photos (D27)
`jobs/house_style.py` OMELETTE (= OMELETTE_OVAL): a classic French omelette folded into a plump oval, satiny, an even pale
lemon-yellow, glossy with butter, in the centre of the wide ivory coupe plate with the thin gold rim; each filling shows
at its open end; one small garnish on top. Same cream background, high three-quarter view and light as every post.
Z-Image draws this oval for the half-moon wording too (v2, 8 Dec 2026), so the post uses it (Albert told; his call).
Masters: job omelette_v2, pick 01_herb_a_s51. Clean base: omelette_clean2 00_clean_s2 (texture kept), retouched to
assets/omelette/00_clean_r.png (BASE PASS). Cover: B7 (Albert, 01:15, D31) -> assets/omelette/cover.jpg.

## Card layout
- Ingredients: "Omelette" (eggs, butter, salt; herbs or spice that go into the egg) and "Filling & garnish" (at most 4).
- Method: 5 steps. Step 1 cooks the filling (or beats the eggs where nothing needs cooking); the egg step always ends
  "until just set, with no liquid egg left" (D29, validator E58); the last step folds and slides it onto the plate.
- Time badge: about 10 minutes, no waiting.

## Formula (one omelette) and sources
| | Amount | Why |
|---|---|---|
| Large eggs | 3 | the standard single omelette (Once Upon a Chef; BBC Good Food) |
| Butter | 10 g (2 tsp) | enough to coat a 20 cm pan; a tablespoon is the upper end |
| Fine salt | 1.5 g (¼ tsp) | beaten into the eggs |
| Filling | 60-100 g in all | more than that will not fold and tears the omelette |
| Cheese | 30-40 g | melts in the fold |
| Pan | 20 cm (8 in) non-stick | a bigger pan spreads 3 eggs too thin and they overcook |
| Heat | medium-low | sets the eggs without browning (the French style D27 shows) |

- Once Upon a Chef, "How to make an omelette": 3 large eggs, 1 tbsp butter, 8-inch non-stick, medium-low; cook raw meat
  or vegetables first and add fillings once the eggs are about 75% set; don't overfill.
- BBC Good Food, "Ultimate French omelette": 20 cm non-stick pan on a medium heat.
- egginfo.co.uk (British Lion eggs): pan size matters; too large spreads the omelette thin and it overcooks.
- America's Test Kitchen, Denver omelet: 3 eggs, ham, green pepper, onion, cheese; vegetables sautéed first.
- Masala omelette (SBS, delicious. / Cyrus Todiwala, Tesco Real Food): onion, tomato, green chilli and coriander go into
  the beaten eggs; ground turmeric or garam masala; ghee or oil.

## Food safety (D29)
Egg Safety Center (US egg producers, FDA Egg Safety Rule): omelettes are safe at 71 °C (160 °F), seen as "no visible
liquid egg remaining". Every card cooks to that cue, so ordinary eggs are fine (no pasteurised-egg line). The validator
accepts "no liquid egg" as the cooked cue for an egg dish (E58).
Pregnancy (NHS "Foods to avoid in pregnancy"; FSA July 2023 listeria advice):
- Cold-smoked salmon (card 06) is only warmed in the fold, and the NHS says it must be cooked until steaming hot. A tip
  says: pregnant? use hot-smoked salmon.
- Soft goat's cheese with a white rind (chèvre) is also on the steaming-hot list. Card 10 names "soft rindless goat's
  cheese", which the NHS lists as safe when pasteurised.
- Chorizo (card 09) is a cured meat; it is fried until sizzling first, so it is cooked.

## Flavour table (D28)
| # | Omelette | Filling (into the fold) | Garnish (all new to the render list: 3 seeds) |
|---|---|---|---|
| 01 | French Herb | chives, parsley, tarragon beaten into the eggs | finely chopped chives |
| 02 | Cheddar | 40 g mature cheddar | a small pile of grated cheddar |
| 03 | Ham & Cheese | 40 g cooked ham, 30 g Emmental | a flat-leaf parsley sprig |
| 04 | Mushroom & Gruyère | 80 g sliced chestnut mushrooms, sautéed; 30 g Gruyère | 3 mushroom slices + a thyme sprig |
| 05 | Spinach & Feta | 40 g baby spinach, wilted; 40 g feta | crumbled feta |
| 06 | Smoked Salmon & Dill | 50 g smoked salmon, 20 g cream cheese, dill | a salmon curl + a dill sprig |
| 07 | Tomato, Mozzarella & Basil | 6 cherry tomatoes, 40 g mozzarella | half a cherry tomato + a basil leaf |
| 08 | Masala | red onion, tomato, green chilli, coriander, turmeric beaten into the eggs | coriander leaves + 3 chilli slices |
| 09 | Chorizo & Pepper | 40 g chorizo, 50 g red pepper, sautéed | 2 crisp chorizo slices |
| 10 | Asparagus & Goat's Cheese | 4 asparagus spears, cooked; 40 g goat's cheese | 2 asparagus tips + goat's cheese crumbs |
| 11 | Denver | 40 g ham, green pepper, onion (sautéed), 30 g cheddar | sliced spring onion |
| 12 | Bacon & Cheddar | 2 rashers bacon, crisp; 30 g cheddar | crumbled crisp bacon |

## Allergens
Eggs and milk on every card; fish (06). Gruyère and traditional feta and Emmental are often made with animal rennet:
the caption names the cheeses that are not vegetarian (caption.py rule).
