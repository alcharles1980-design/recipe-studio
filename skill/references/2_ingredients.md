# 2. Ingredients: what goes in the lists and how it is written

Each card has two lists: **base** (the dessert) and **sauce & garnish**. The lists are the contract with the reader
and with the photo: everything used is listed, everything listed is used, and what is in the photo is in the list.

## 2.1 Naming
- Generic names, no brands. Recognisable in the UK, US and elsewhere.
- Add the **specification** in brackets whenever it changes the result:
  - cream and milk by fat: `Heavy cream (35%)`, `Whole milk` (whole = about 3.5%)
  - chocolate by cocoa: `Dark chocolate (70%)`
  - gelatin by strength: `Gelatin (200 bloom)`
  - `Coconut milk (full-fat)`, `Matcha (culinary grade)`, `Pistachio paste (100%)`, `Butter, unsalted`,
    `Eggs (large)`, `Plain flour`
- Write the **preparation after a comma**: `Vanilla bean, split`, `Espresso, hot`, `Pistachios, chopped`,
  `Raspberry purée, sieved`, `Cream, warm`.
- Use the fat % rather than regional names (double / heavy / thickened / whipping cream all differ by country).
- Garnish lines may combine items: `Fresh raspberries, mint`.

## 2.2 Order (the same pattern on every card of a post)
- **Base**: main liquids (cream, milk or their replacement), sugar, the flavouring, the setting agent, its water.
- **Sauce & garnish**: sauce ingredients in the order they are used, then garnish last.
- **Savoury dishes** (spaghetti): the first list is the sauce, in the order the steps use it (E150); the second list,
  "Pasta & finish", holds the pasta ("Spaghetti (dried)"), the salt for its water, and the garnish.
- Give the US name once for UK-only names: chestnut (cremini) mushrooms, courgette (zucchini), aubergine (eggplant),
  coriander (cilantro) (E149). Name the cheese type where it matters (Pecorino Romano) and egg size (large).

## 2.3 Limits (what fits the card at the design size)
- Base: up to **6 lines**. Sauce & garnish: up to **4 lines**.
- Ingredient name: up to about **24 characters**; UK amount up to about 8 characters; US amount up to about
  15 characters ("¼ cup + 3 tbsp").
- If a flavour needs more lines, simplify (combine garnish, drop an optional extra) rather than shrink the text.

## 2.4 Completeness and consistency checks
- Every ingredient appears in the method (or, for a garnish, in the photo and the tips).
- Every ingredient the method mentions is in a list (including water for blooming).
- The garnish in the photo = the garnish line(s); the sauce colour in the photo = the sauce listed.
- The same ingredient has the same name on every card ("Heavy cream (35%)" everywhere, not "cream" on one card),
  and the method uses the list's word ("vanilla bean", never "vanilla pod" beside it; validate.py's SYNONYMS table).
- The same preparation is written the same way on every card: if a tip says to sieve the purée, the line says
  `..., sieved` (validate.py warns).
- **Anything on top in the photo or the tips is counted in a list**: a dusting kept back from the sauce's matcha is
  in that line's amount ("Matcha (culinary grade) 5 g" with "keep a pinch back to sift on top").
- `tools/validate.py` flags list items the method never mentions.

## 2.5 Food-science traps (must be handled in the recipe, not left to luck)
- **Enzyme fruits stop gelatin setting** when raw or frozen: pineapple, kiwi, mango, papaya, figs, guava,
  ginger root. Use tinned fruit or purée, or simmer the fresh fruit or purée first (heat destroys the enzymes),
  and say so on the card. Fresh pieces as a garnish on top are fine if added just before serving.
- **Boiling weakens gelatin**: heat the base to 80-85 °C, never boil after the gelatin goes in.
- **Acidic purées can split hot cream**: let the base cool about 5 minutes before whisking them in.
- **Chocolate and cocoa butter firm the set**; white chocolate also adds sugar.
- **Low-fat and plant milks set softer**; adjust the setting agent or say "serve in glasses".
- **Raw or lightly cooked egg** (tiramisu, mousse): pasteurised eggs, named in the line ("Egg yolks (large,
  pasteurised)"), or a step that cooks the egg mixture to 70 °C (158 °F). validate.py fails otherwise (E58).
- **Cooked egg dishes** (omelettes, scrambles): a step that cooks the eggs "until just set, with no liquid egg left"
  (the visible cue for 71 °C / 160 °F); validate.py accepts it as cooked (E58, D29).
- **Pregnancy advice** keeps the source's exact condition (E160): soft cheese only "pasteurised" (and rindless for
  goat's cheese, NHS); cold-smoked or cured fish "heated until steaming hot" (NHS; FDA and CDC say the same of
  refrigerated smoked seafood, hot-smoked included). Never credit a source with advice it does not give. validate.py
  and caption.py fail a pregnancy line that drops the condition.
- **Alcohol** (Marsala, rum, liqueur): a tip with an alcohol-free swap; the caption says it contains alcohol
  (validate.py warns otherwise, E59). Caffeine (espresso, matcha) is also named in the caption (E100).
- **New ingredient?** `tools/us_measures.py` raises on a name it does not know: add its density from King Arthur's
  weight chart or USDA, more specific names above general ones (E32).

## 2.6 Allergens and diet (for the caption, not the card)
- Note the main allergens of the post in the caption: milk, nuts (and which), eggs, gluten, sesame, soy.
- Gelatin is an animal product: the dessert is not vegetarian; say so if asked, or offer an agar version only when
  a tested ratio is in the dish file.
- Flag alcohol if any card uses it.

## 2.7 Example (card 01, panna cotta) - each line is [name, UK, US] (DECISIONS D14)
Base: `Heavy cream (35%)` 400 g / 1⅔ cups, `Whole milk` 200 g / ¾ cup + 1 tbsp, `Sugar` 70 g / ⅓ cup,
`Vanilla bean, split` 1, `Gelatin (200 bloom)` 9 g / 1 tbsp, `Cold water` 45 g / 3 tbsp.
Sauce & garnish: `Sugar` 100 g / ½ cup, `Cream, warm` 90 g / ¼ cup + 2 tbsp, `Butter` 20 g / 1½ tbsp,
`Flaky sea salt` 2 g / ¾ tsp.
On the card the UK and US amounts sit side by side under small "UK" and "US" column labels.
