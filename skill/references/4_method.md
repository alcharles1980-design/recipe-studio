# 4. Method and Quick Tips: how the cooking instructions are written

Goal: a home cook can follow the five steps without guessing, and the three tips save them from the usual failures.

## 4.1 The five steps
- **Start long waits early** (water on to boil in step 1) and say what a finished component does while the next cooks
  ("off the heat") (E165).
- **Exactly 5 steps** per card (the layout holds five two-line steps).
- **Up to about 100 characters each** (two lines in the column); the sauce step may run to about 110 (three lines).
- **Imperative**, starting with a verb or a short lead-in: "Bloom...", "Heat...", "Off the heat, ...",
  "Pour...", "For the sauce, ...".
- **One stage per step**, in the real order of work.
- **Every step that heats says the temperature** in °C (°F) or a visual cue; every wait says how long.
- **Visual cues** a beginner can see: "until dissolved", "to amber", "until glossy", "until some burst".
- Name ingredients as they appear in the list (shortened is fine: "the cream", "the purée").
- Same action, same words on every card ("Pour into 6 lightly oiled 120 ml (½ cup) moulds. Chill for 6 hours or overnight.";
  every 80–85 °C step ends "Do not boil.").
- **Every hot sauce cools for a stated time before it meets the panna cotta**, and the sauce step **ends** with that
  cooling, after the last thing goes in ("...whisk in the matcha; cool 10 minutes.", not "cool 5 minutes, whisk in the
  matcha."). validate.py warns when the cooling comes before the last addition.
- **Every frying step gives a heat level or a visible cue** ("over a medium heat", "until tender", "until golden") and
  says where the food goes after ("tip onto a plate", "drain on kitchen paper") (E161, E155).
- **Every cooling has a time** ("cool 5 minutes", "cool 15 minutes"); **every warm ingredient has a heating cue**
  ("heat the cream until steaming"); **every flavouring is fully used** ("vanilla bean and scraped seeds").
- **Every liquid that goes into hot caramel is hot** and the step says so ("slowly whisk in the espresso and cream,
  both steaming"). A list line "Espresso, hot" is not enough when the espresso was brewed earlier for the base.
- **Garnish made from the sauce or caramel**: say when to take it out ("before adding the cream, spoon a little
  caramel onto baking paper").
- No filler ("carefully", "simply"), no brand names, UK spelling.

## 4.2 Standard skeleton for set desserts (panna cotta)
1. Prepare the setting agent: "Bloom the gelatin in the cold water for 10 minutes."
2. Heat the base with its flavour: "Heat the cream, milk and sugar to 80–85 °C (176–185 °F). Do not boil."
3. Combine off the heat and strain: "Off the heat, stir in the gelatin until dissolved. Strain."
   (fruit purée: "...; cool 5 minutes, then whisk in the purée. Strain.")
4. Portion and set: "Pour into 6 lightly oiled 120 ml (½ cup) moulds. Chill for 6 hours or overnight."
   (Give the mould size, not a shape word the photo may not match.)
5. The sauce: "For the sauce, ..." (with its own cue or time).
Unmoulding, storage and make-ahead go in the tips, not the steps.

Pasta (spaghetti, `dishes/spaghetti.md`): sauce -> "Boil the spaghetti in 4 litres (4 qt) of water with the salt until
al dente; keep 250 ml (1 cup) pasta water." -> toss in the sauce with pasta water (eggs and cheese off the heat) ->
4 bowls with the garnish. Claims about a dish's tradition need a source in the brief (E146).

Folded desserts (mousse, `dishes/mousse.md`): bloom -> heat the milk / a third of the purée (or make the caramel)
and dissolve or melt off the heat -> "cool N minutes, until just warm" -> whip the cream to soft peaks, fold in the
base in two goes, fill 6 glasses of 180 ml (¾ cup), chill 4 hours -> the top layer and garnish.

Other dish types get their own skeleton in `dishes/<dish>.md` (e.g. baked: prepare tin, make base, make filling,
bake with time + doneness cue, cool/chill), still 5 steps.

## 4.3 Safety and failure points that must be in the steps or tips
- **Raw meat, poultry, fish or prawns**: a step gives a visible doneness cue - "until no pink is left", "until
  tender", "pink and opaque", "flakes easily" (validate.py fails a card without one, E163).
- **Rice dishes**: serve straight away; a tip or the caption says to chill leftovers within an hour, eat them
  within a day and reheat once, until steaming hot (Food Standards Scotland, NHS).
- Hot caramel: "slowly whisk in" every time, or a tip that it spits (validate.py fails without it).
- Gelatin: never boil after it goes in.
- Enzyme fruits: tinned or cooked (2_ingredients.md 2.5).
- Purée into the hot base: "cool 5 minutes, then whisk in the purée" (validate.py fails without it).
- Turning out: dip the mould in hot water for about 3 seconds, then invert.
- Raw egg: pasteurised eggs, or cook the egg mixture to 70 °C (158 °F) with a cue ("until it coats the back of a
  spoon") (validate.py fails without it, E58).
- Alcohol: an alcohol-free swap in a tip (E59).
- A base that is folded into whipped cream: the cooling step ends "until just warm" with a time sized for the hottest
  base (caramel about 30 minutes) (validate.py warns without it, E140).
- Chocolate melted by hot liquid: when the chocolate weighs more than about 1.5 x the liquid, heat the liquid "until
  just simmering" and wait 2 minutes before stirring; with gelatin, stir it in off the heat (E141).
- A whole stone fruit on top (cherry, olive, date, lychee, apricot, plum): "(stone in)" in a tip, or pit it
  (validate.py warns without it, E139).
- Anything dairy or otherwise low-acid kept back for more than about 2 hours (caramel, custard, cream): say where it
  waits - "chill, covered" (E142). Fruit coulis, compotes and purées (high-acid) are exempt.

- Liquid into hot oil or caramel: "off the heat" or "(it spits)" in the step (E148).
- Every cooked savoury sauce that gets no salt from cheese, cured meat or anchovy says "salt to taste", never only "a
  pinch" for a large pot; oil sauces seasoned only by salted pasta water say so in a tip (E151). When a step is shortened
  to fit, keep its visible end cue (E157). An emulsified pasta sauce gives its heat
  for the toss and says to add pasta water as it tightens (E152). Batches: say how the fat is split and when they are
  combined (E153). Every step that moves food says where it goes ("into the pan") (E155).
- The same action takes the same time on every card (sliced garlic from cold oil, low heat: 4–5 minutes) (E50).

## 4.4 Quick Tips (the panel on every card)
- A tip that adds an optional ingredient says how to prepare it and at which step it goes in (E167).
- **Exactly 3 tips**, each up to about **80 characters**, each true and actionable.
- One tip of each kind:
  1. **Success** - the one thing that makes this flavour work (technique, temperature, order).
  2. **Ingredient** - which one to buy, or a swap that works.
  3. **Finish** - garnish, serving, storage or make-ahead.
- No tip repeated across cards, except a general one (turning out, gelatin sheets) which appears once, on card 01.
- No tip may contradict the steps or the photo.

## 4.5 Examples
Good step: "For the sauce, cook the sugar to amber, then slowly whisk in the espresso and cream."
Bad step: "Make the sauce." (no method, no cue)
Good tip: "Raw mango can stop gelatin setting: use tinned purée or simmer fresh purée first."
Bad tip: "Use quality ingredients." (not specific, not actionable)
