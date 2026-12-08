# 6. The content file: `content/<dish>.json`

One file per post. `render.py` builds the slides from it; `tools/validate.py` checks it. Copy
`content/pannacotta.json` and change the values.

| Field | Type | Rule |
|---|---|---|
| `dish` | text | "Panna Cotta" |
| `series` | text | Card kicker, e.g. "10 Panna Cotta Variations" |
| `serves` | text | "Serves 6" (matches the method's mould count) |
| `photos` | path | `assets/<dish>` |
| `tips_label` | text, optional | Default "Quick Tips" (DECISIONS D13) |
| `cover.photo` | file | `cover.jpg` (Albert's pick) |
| `cover.number` | text | "10" |
| `cover.title` | text | Dish name, shown in capitals |
| `cover.script` | text | "Variations" |
| `cover.label` | text | "Recipe Cards" (DECISIONS D10) |
| `cover.subtitle` | text | One line, up to about 50 characters |
| `cover.meta` | 3 items | `{icon: hat|clock|cards, main, sub}`: Easy / Home recipes; hands-on time / + waiting time; N Recipes / Full recipe cards |
| `cover.swipe` | text | "Swipe for the full recipe cards" |
| `recipes[]` | N items | One per card, in order |
| `recipes[].n` | text | "01" ... "10" |
| `recipes[].photo` | file | `NN_<short>.jpg` in `photos` |
| `recipes[].title` | 2 texts | Line 1 flavour, line 2 dish (up to about 16 characters each) |
| `recipes[].short` | text | Closing-grid name, up to 18 characters, unique |
| `recipes[].tagline` | text | Up to about 55 characters, unique |
| `recipes[].base` | up to 6 x [name, UK, US] | 2_ingredients.md, 3_quantities.md; US filled by `tools/us_measures.py fill` |
| `recipes[].sauce` | up to 4 x [name, UK, US] | Sauce then garnish |
| `recipes[].method` | exactly 5 texts | Up to about 100 characters each (4_method.md) |
| `recipes[].notes` | exactly 3 texts | The Quick Tips, up to about 80 characters each |
| `recipes[].set_note` | text, optional | Why this card's setting agent is outside the usual range (e.g. "chocolate firms the set") |
| `closing.heading` | text | "Which one will you make first?" |
| `closing.save` / `share` / `follow` | texts | Save, share and follow lines |

Validate, then render:
```bash
python tools/us_measures.py fill content/<dish>.json   # add the US column (UK grams -> US cups / spoons / oz)
python tools/validate.py content/<dish>.json     # FAIL lines must be fixed; WARN lines must be read
python render.py content/<dish>.json             # then look at every slide
```

## Optional fields (added 7 Dec 2026)
- `"sauce_label"` on a recipe: the heading of its second list (default "Sauce & garnish"; e.g. "Topping" for a dish
  with no sauce).
- `"caption_name"` on a recipe: a longer name for the caption's flavour list and allergen line when `short` drops part
  of the flavour (E137). `"thumb_y"`: the closing-slide tile's vertical centre (0.43-0.5) for a tall garnish.
- Write volumes in full where a lone letter could read as a digit: "4 litres (4 qt)", never "4 l" (E147).
- `"accepted_warnings"` on the post: `[{"match": "<text in the warning>", "why": "<reason>"}]`. precheck fails any
  validate.py warning that is not listed here (E93).
