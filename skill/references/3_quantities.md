# 3. Quantities: units, rounding, ratios and checks

Goal: every number on a card is right, realistic for a home kitchen, and in one consistent format.

## 3.1 Units and format
- **Grams** for everything you can weigh, liquids included (water, milk, cream: 1 g is about 1 ml).
- **Counts** only where natural: `1` vanilla bean, `18` coffee beans, `1 lime` (zest), `2 large` eggs.
- `to finish` only for garnish that is to taste (herbs, zest, a few berries).
- No cups or spoons on the cards (Albert's default: grams only).
- Format: number, space, unit - `400 g`, `9 g`; ranges with an en dash - `80–85 °C`.
- **Temperatures in °C with °F in brackets** every time: `80–85 °C (176–185 °F)`, `85 °C (185 °F)`.
- Times in minutes and hours: `10 minutes`, `6 hours or overnight`.
- Fractions only for whole items or sheets: `4½ gold-strength sheets`.

## 3.2 Rounding
| Amount | Round to |
|---|---|
| 100 g and above | nearest 10 g (5 g if it matters) |
| 20-100 g | nearest 5 g |
| under 20 g | whole grams |
| setting agents, raising agents, salt | whole grams (never round away a setting agent) |

## 3.3 Yield and portions
- State servings on the card (`Serves 6`) and make the method pour into the same number of moulds.
- Check the portion: base total / servings. For panna cotta aim for 110-130 g (a 120 ml dome mould).
- Sauce: about 20-30 g per serving (120-180 g for 6).

## 3.4 Ratios (the dish file holds the exact rules; panna cotta shown here)
- **Gelatin for a turned-out panna cotta**: about **1.1-1.4%** of the base weight (200 bloom). Softer, served in a
  glass: about 0.8-1.0%. Published home recipes range from about 3/4 to 1 teaspoon of powder per cup of dairy;
  our 9 g in about 715 g (1.26%) sits at the firm end because ours are turned out of a dome.
- Chocolate versions: about 0.8-1.0% (chocolate firms the set). Fruit-purée versions: about 1.2-1.4%.
- **Bloom water** for powder: 5 times the gelatin weight (9 g -> 45 g).
- **Sugar**: about 8-11% of the base; cut it when a sweet ingredient goes in (white chocolate, sweetened purée).
- Record any new dish's ratios, with sources, in `dishes/<dish>.md` before writing its recipes.

## 3.5 Gelatin conversions (put one in a Quick Tip on card 01)
| Sheet grade | Bloom (approx.) | Weight per sheet (approx.) |
|---|---|---|
| Bronze | 125-140 | 3.3 g |
| Silver | 160 | 2.5 g |
| Gold | 200 | 2 g |
| Platinum | 230-250 | 1.7 g |
- One sheet of any grade sets about the same amount of liquid, so count sheets, not grams, when swapping grades.
- 9 g of 200-bloom gelatin = about 4½ gold sheets. Sheets: soak in plenty of cold water, squeeze, then use
  (no measured water). Powder: sprinkle over the measured cold water, leave 10 minutes.

## 3.6 Time badge (cover)
- Hands-on time = the active steps added up, rounded to 5 minutes (panna cotta: about 25 min with the sauce).
- Plus the waiting time as its own line (`+ 6 h to set`, `+ 1 h to cool`, `bakes 45 min`).

## 3.7 Checks (`python tools/validate.py content/<dish>.json`)
It computes for every card: base total, portion weight, gelatin %, sugar %, bloom water, and flags anything outside
the dish's ranges, any quantity in the wrong format, and any °C without its °F.
