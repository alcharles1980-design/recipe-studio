# Dish brief: 9 Cheesecake Styles (D77-D79, 10 Dec 2026)

**Serving form (D77):** each card shows one neat slice standing on the gold-rim coupe plate, its cut side to the camera
so the layers show, with a small topping; no fork, no bite. The cover shows one whole uncut cheesecake.
House style `CHEESECAKE_SLICE` / `CHEESECAKE_WHOLE` and `cheesecake_master_prompt` in `jobs/house_style.py`.

**Size (D79):** a 20 cm (8 in) springform tin, lined; serves 10.

## Base formulas (checked ratios)
| Kind | Formula for a 20 cm tin | Sources |
|---|---|---|
| Baked (New York, chocolate, caramel, lemon) | 600 g full-fat cream cheese, 150 g sugar, 3 eggs, 150 g soured cream, 15 g flour; base 150 g digestives + 60 g butter; 160 °C (140 °C fan) 55 min, cool in the oven 1 h, chill 4 h+ | BBC Good Food New York cheesecake (scaled from 23 cm); King Arthur |
| Basque burnt | 600 g cream cheese, 180 g sugar, 4 eggs, 250 g double cream, 15 g flour; 220 °C 35 min; no base | La Viña method as published by BBC Good Food / NYT Cooking |
| Japanese soufflé | 250 g cream cheese, 100 g milk, 50 g butter, 6 eggs separated, 100 g sugar, 60 g flour, 20 g cornflour; water bath, 160 °C 70 min | Just One Cookbook (scaled to 20 cm) |
| Italian ricotta | 600 g ricotta (drained), 150 g sugar, 4 eggs, 30 g flour, orange zest; 170 °C 60 min | BBC Good Food baked ricotta cheesecake |
| No-bake (vanilla berry, speculoos) | 500-600 g cream cheese, 60-100 g icing sugar, 250-300 g double cream whipped; base 200-250 g biscuits + 80-90 g butter; chill 6 h+ | BBC Good Food no-bake cheesecake; Lotus Biscoff recipes |

Validator RULES `cheesecake`: portion 70-170 g a slice, sugar 6-30% of the filling.

## Food safety
- Baked styles: an oven at 160-220 °C for 35-70 minutes sets the eggs (validate E58 oven rule); cue = set at the edge
  with a slight wobble in the centre.
- Basque centre stays soft: British Lion eggs named on the card (D63 rule as used for runny yolks).
- No-bake styles use no eggs and no gelatin (vegetarian-friendly apart from the cheese's rennet, noted by caption.py).
- Chill and keep in the fridge; cream cheese desserts within 3 days.

## Flavour table
| # | Style | Topping (photo) |
|---|---|---|
| 01 | New York | strawberry sauce |
| 02 | Basque burnt | none, burnt top |
| 03 | Japanese soufflé | icing sugar dusting |
| 04 | Italian ricotta | orange zest curls |
| 05 | No-bake vanilla berry | raspberries and blueberries |
| 06 | Chocolate | chocolate shavings |
| 07 | Speculoos no-bake | biscuit spread layer, one whole biscuit |
| 08 | Salted caramel | caramel drip, salt flakes |
| 09 | Lemon swirl | lemon curd swirl |
