"""US measures beside the UK (metric) grams on every recipe card (Albert, 7 Dec 2026: "quote both measurements,
US and UK, side by side").

  python tools/us_measures.py fill content/pannacotta.json     # add/refresh the US column in the content file
  python tools/us_measures.py show content/pannacotta.json     # print UK | US | error for every line

Each ingredient line in the content file becomes [name, UK, US], e.g. ["Heavy cream (35%)", "400 g", "1⅔ cups"].
Liquids and soft ingredients go to cups / tablespoons / teaspoons (US cup 236.6 ml, tbsp 14.8 ml, tsp 4.9 ml);
chocolate to ounces (as US recipes do); counts ("1", "18", "1 lime") and "to finish" stay as they are.

Grams per US measure (checked 7 Dec 2026):
- liquids: USDA FoodData Central household weights - heavy cream 238 g/cup, whole milk 244 g/cup, water 237 g/cup;
  canned coconut milk 241 g/cup and lemon/lime juice 14 g/tbsp (King Arthur Ingredient Weight Chart)
- solids: King Arthur Ingredient Weight Chart - granulated sugar 198-200 g/cup, butter 113 g per 8 tbsp, pistachio
  paste 78 g per 1/4 cup, shelled pistachios 60 g per 1/2 cup, large coconut flakes 60 g/cup, desiccated coconut 85 g/cup, raspberries 120 g/cup,
  blueberries 140-170 g/cup, matcha 12 g per 2 tbsp, Diamond Crystal kosher salt 8 g/tbsp
- powdered gelatin: Knox 7 g envelope = 2 1/4-2 1/2 tsp -> about 2.9 g/tsp (9 g = 1 tbsp)
- fruit purées and passion fruit pulp: about 1.0-1.05 g/ml -> 240-250 g/cup
"""
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

TSP_PER_CUP = 48
# keyword (lower case, first match wins) -> ('cup', grams per cup) | ('tsp', grams per tsp) | ('oz',)
DENSITY = [
    # specific names first: the first match wins, so "buttermilk" must come before "butter", "icing sugar" before
    # "sugar", "cream of tartar" / "cream cheese" before "cream", "condensed milk" before "milk" (audit, 7 Dec 2026).
    # Sources: King Arthur Baking ingredient weight chart; USDA FoodData Central for liquids.
    ('cream of tartar', ('tsp', 3.0)),
    ('cream cheese', ('cup', 227)),
    ('mascarpone', ('cup', 227)),
    # cheesecake post (10 Dec 2026); specific names first. Sources: King Arthur weight chart (crumbs, brown sugar),
    # USDA FoodData Central household measures
    ('chocolate digestives', ('cup', 99)),     # crushed biscuit crumbs, as King Arthur graham cracker crumbs
    ('digestive biscuits', ('cup', 99)),
    ('speculoos biscuit spread', ('cup', 258)),# USDA cookie butter / nut spreads: 2 tbsp = 32 g
    ('speculoos biscuits', ('each', 7.8)),   # Lotus label: 250 g pack = 32 biscuits; used whole (E214)
    ('soured cream', ('cup', 230)),            # USDA sour cream: 1 cup = 230 g
    ('ricotta', ('cup', 246)),                 # USDA ricotta: 1 cup = 246 g
    ('strawberries', ('cup', 152)),            # USDA strawberries, halves: 1 cup = 152 g
    ('raspberries', ('cup', 123)),             # USDA raspberries: 1 cup = 123 g
    ('blueberries', ('cup', 148)),             # USDA blueberries: 1 cup = 148 g
    ('lemon curd', ('tbsp', 20)),              # USDA lemon curd: 1 tbsp = 20 g
    ('salted caramel sauce', ('tbsp', 20.5)),  # USDA caramel topping: 2 tbsp = 41 g
    ('caramel sauce', ('tbsp', 20.5)),
    ('light brown sugar', ('cup', 213, 'packed')),  # King Arthur brown sugar, packed: 1 cup = 213 g (cookie r2#6)
    ('fine sea salt', ('tsp', 6.0)),           # USDA table salt: 1 tsp = 6 g
    # fried rice post (8 Dec 2026); specific names first. Sources: USDA FoodData Central household measures (label
    # where USDA has none)
    # couscous post (10 Dec 2026)
    # fried chicken post (10 Dec 2026)
    ('paprika', ('tsp', 2.3)),                 # USDA paprika: 1 tsp = 2.3 g
    ('panko', ('cup', 50)),                    # USDA panko: 1 cup = 50 g (label 1/2 cup = 25 g)
    ('potato starch', ('cup', 160)),           # label: 1/4 cup = 40 g
    ('hot sauce', ('tsp', 5.0)),               # USDA hot sauce: 1 tsp = 4.7 g; label 1 tsp = 5 g
    ('cayenne', ('tsp', 1.8)),                 # USDA cayenne pepper: 1 tsp = 1.8 g
    ('garlic granules', ('tsp', 3.1)), ('garlic powder', ('tsp', 3.1)),   # USDA garlic powder: 1 tsp = 3.1 g
    ('onion powder', ('tsp', 2.4)),            # USDA onion powder: 1 tsp = 2.4 g
    ('cajun seasoning', ('tsp', 2.7)), ('peri-peri seasoning', ('tsp', 2.7)),   # label: 1 tsp = 2.7 g
    ('blue cheese', ('cup', 135)),             # USDA blue cheese, crumbled: 1 cup = 135 g
    ('sour cream', ('cup', 230)),              # USDA sour cream: 1 cup = 230 g
    ('sweet chilli sauce', ('tsp', 6.7)),      # label: 1 tbsp = 20 g
    ('passata', ('cup', 245)),                 # as USDA tomato puree: 1 cup = 250 g
    ('lemon pepper', ('tsp', 2.5)),            # label: 1 tsp = 2.5 g
    ('capers', ('tsp', 3.0)),                  # USDA capers, canned: 1 tbsp = 8.6 g
    ('cornichons', ('oz',)), ('gherkins', ('oz',)),
    ('giant couscous', ('cup', 168)),          # label (pearl couscous): 1/3 cup = 56 g
    ('couscous', ('cup', 173)),                # USDA couscous, dry: 1 cup = 173 g
    ('vegetable stock', ('cup', 240)),         # as USDA broth: 1 cup = 240 g
    ('dried apricots', ('cup', 130)),          # USDA apricots, dried, halves: 1 cup = 130 g
    ('mint leaves', ('cup', 25)),              # as fresh mint above
    ('ras el hanout', ('tsp', 2.0)),           # label: 1 tsp = 2 g
    ('golden raisins', ('cup', 145)),          # USDA raisins, golden: 1 cup packed = 165 g; loose 145 g
    ('harissa', ('tsp', 5.0)),                 # label: 1 tsp = 5 g
    ('pomegranate seeds', ('cup', 174)),       # USDA pomegranate arils: 1 cup = 174 g
    ('pistachios', ('cup', 123)),              # USDA pistachios, shelled: 1 cup = 123 g
    ('pine nuts', ('cup', 135)),               # USDA pine nuts: 1 cup = 135 g
    ('sun-dried tomatoes', ('cup', 110)),      # USDA sun-dried tomatoes packed in oil, drained: 1 cup = 110 g
    ('basil pesto', ('tsp', 5.3)),             # label: 1 tbsp = 16 g
    ('chorizo', ('oz',)), ('halloumi', ('oz',)), ('lamb mince', ('oz',)),
    ('cooked jasmine rice', ('cup', 158)),     # USDA rice, white, long-grain, cooked: 1 cup = 158 g
    ('white pepper', ('tsp', 2.4)),            # USDA spices, pepper, white: 1 tsp = 2.4 g
    ('oyster sauce', ('tsp', 6.0)),            # USDA oyster sauce: 1 tbsp = 18 g
    ('curry powder', ('tsp', 2.0)),            # USDA curry powder: 1 tsp = 2.0 g
    ('kecap manis', ('tsp', 6.7)),             # label: 1 tbsp = 20 g
    ('sambal oelek', ('tsp', 5.0)),            # label: 1 tsp = 5 g
    ('kimchi juice', ('tsp', 5.0)),            # as water-like brine: 1 tbsp = 15 g
    ('kimchi', ('cup', 150)),                  # USDA kimchi: 1 cup = 150 g
    ('chilli oil', ('tsp', 4.0)),              # label (crispy chilli in oil): 1 tbsp = 12 g
    ('sichuan peppercorns', ('tsp', 2.0)),     # label, whole: 1 tsp = 2 g
    ('sweetcorn', ('cup', 136)),               # USDA corn, frozen kernels: 1 cup = 136 g
    ('peas and carrots', ('cup', 134)),        # USDA peas and carrots, frozen: 1 cup = 134 g
    ('beansprouts', ('cup', 104)),             # USDA mung bean sprouts: 1 cup = 104 g
    ('basil leaves', ('cup', 24)),             # USDA basil, fresh, whole leaves: 1 cup = 24 g
    ('cashew nuts', ('cup', 137)),             # USDA cashews, whole: 1 cup = 137 g
    ('char siu', ('oz',)), ('ham', ('oz',)), ('prawns', ('oz',)), ('chicken', ('oz',)),
    # Thai curry post (8 Dec 2026); specific names first. Sources: USDA FoodData Central household measures (branded
    # entries where USDA has no generic one)
    ('vegetable oil', ('tsp', 4.5)),          # USDA vegetable oil: 1 tbsp = 13.6 g
    ('soy sauce', ('tsp', 5.3)),              # USDA soy sauce: 1 tbsp = 16 g
    ('fried shallots', ('cup', 56)),          # as crispy fried onions (USDA branded: 2 tbsp = 7 g)
    ('steak', ('oz',)),
    ('curry paste', ('tsp', 5.0)),            # USDA branded Thai red curry paste: 1 tbsp = 15 g
    ('fish sauce', ('tsp', 6.0)),             # USDA fish sauce: 1 tbsp = 18 g
    ('jasmine', ('cup', 185)),                # USDA long-grain white rice, raw: 1 cup = 185 g
    ('chicken stock', ('cup', 240)),          # USDA chicken broth: 1 cup = 240 g
    ('egg noodles', ('oz',)),                 # dried nests: weighed
    ('green beans', ('cup', 110)),            # USDA snap beans, 1/2 in pieces: 1 cup = 110 g
    ('potatoes', ('cup', 150)),               # USDA potatoes, diced: 1 cup = 150 g
    ('peanuts', ('cup', 146)),                # USDA peanuts, dry-roasted: 1 cup = 146 g
    ('pineapple', ('cup', 165)),              # USDA pineapple chunks: 1 cup = 165 g
    ('pumpkin seeds', ('cup', 129)),          # USDA pumpkin seeds, hulled: 1 cup = 129 g
    ('broccoli', ('cup', 91)),
    ('aubergine', ('cup', 82)),               # USDA eggplant, raw, 1" cubes: 1 cup = 82 g                # USDA broccoli, chopped: 1 cup = 91 g
    ('bamboo shoots', ('cup', 131)),          # USDA bamboo shoots, canned, drained: 1 cup = 131 g
    ('duck', ('oz',)), ('pork', ('oz',)), ('tofu', ('oz',)), ('pumpkin', ('oz',)), ('baby corn', ('oz',)),
    # biryani post (8 Dec 2026); specific names first. Sources: USDA FoodData Central household measures (branded
    # entries where USDA has no generic one)
    ('flaked almonds', ('cup', 92)), ('sliced almonds', ('cup', 92)),   # USDA almonds, sliced: 1 cup = 92 g
    ('cashews', ('cup', 137)),                # USDA cashews, whole: 1 cup = 137 g
    ('pomegranate', ('cup', 174)),            # USDA pomegranate arils: 1 cup = 174 g
    ('fried onions', ('cup', 56)),            # USDA branded crispy fried onions: 2 tbsp = 7 g
    ('tomatoes, chopped', ('cup', 180)),      # USDA tomatoes, chopped: 1 cup = 180 g
    ('mushrooms, quartered', ('oz',)), ('mushrooms, halved', ('oz',)),   # whole pieces: weighed
    ('yogurt', ('cup', 245)), ('yoghurt', ('cup', 245)),   # USDA plain whole-milk yogurt: 1 cup = 245 g
    ('basmati', ('cup', 185)),                # USDA long-grain white rice, raw: 1 cup = 185 g
    ('ginger-garlic paste', ('tsp', 5.0)),    # USDA branded ginger garlic paste: 1 tsp = 5 g
    ('spice mix', ('tsp', 2.0)),              # USDA curry powder: 1 tsp = 2.0 g (biryani / garam masala blends)
    ('peas', ('cup', 134)),                   # USDA green peas, frozen: 1 cup = 134 g
    ('chickpeas', ('cup', 164)),              # USDA chickpeas, canned, drained: 1 cup = 164 g
    ('mixed vegetables', ('cup', 135)),       # USDA mixed vegetables, frozen: 1 cup = 135 g
    ('chicken', ('oz',)), ('lamb', ('oz',)), ('beef', ('oz',)), ('prawns', ('oz',)), ('fish', ('oz',)), ('paneer', ('oz',)),
    # savoury (spaghetti post, 7 Dec 2026); sources: USDA FoodData Central household measures, King Arthur chart
    ('olive oil', ('cup', 216)),              # USDA: 1 tbsp = 13.5 g
    ('fine salt', ('tsp', 6.0)),              # USDA table salt: 1 tsp = 6 g
    ('black pepper', ('tsp', 2.3)),           # USDA ground black pepper: 1 tsp = 2.3 g
    ('chilli flakes', ('tsp', 1.8)),          # USDA crushed red pepper: 1 tsp = 1.8 g
    ('oregano', ('tsp', 1.0)),                # USDA dried oregano: 1 tsp = 1.0 g
    ('thyme', ('tsp', 0.8)),                  # USDA fresh thyme leaves: 1 tsp = 0.8 g
    ('basil', ('cup', 24)),                   # USDA fresh basil, chopped: 1 cup = 24 g (packed leaves ~ the same)
    ('pine nuts', ('cup', 135)),              # USDA pine nuts: 1 cup = 135 g
    ('parmesan', ('cup', 100)),               # King Arthur: grated Parmesan, 1 cup = 100 g (finely grated, loosely packed)
    ('pecorino', ('cup', 100)),               # as Parmesan
    ('olives', ('cup', 135)),                 # USDA ripe olives, pitted: 1 cup = 134 g
    ('capers', ('cup', 136)),                 # USDA capers, canned: 1 tbsp = 8.6 g
    ('mushrooms', ('cup', 70)),               # USDA sliced raw mushrooms: 1 cup = 70 g
    ('tomatoes', ('cup', 240)),               # USDA canned tomatoes: 1 cup = 240 g
    # omelette post (8 Dec 2026); sources: USDA FoodData Central household measures
    ('chives', ('tsp', 1.0)),                 # USDA chives, chopped: 1 tbsp = 3 g
    ('tarragon', ('tsp', 1.0)),               # no USDA or King Arthur fresh entry: measured as chives (USDA 1 tbsp = 3 g), a light chopped herb; 1 g is a pinch either way (omelette r1#25)
    ('parsley', ('cup', 60)),                 # USDA parsley, chopped: 1 cup = 60 g
    ('coriander', ('cup', 16)),               # USDA coriander leaves: 1/4 cup = 4 g
    ('turmeric', ('tsp', 3.0)),               # USDA ground turmeric: 1 tsp = 3 g
    ('ghee', ('cup', 205)),                   # USDA ghee: 1 tbsp = 12.8 g
    ('cheddar', ('cup', 113)),                # USDA cheddar, shredded: 1 cup = 113 g
    ('gruyère', ('cup', 108)), ('gruyere', ('cup', 108)),   # USDA gruyère, shredded: 1 cup = 108 g
    ('emmental', ('cup', 108)),               # USDA Swiss, shredded: 1 cup = 108 g
    ('feta', ('cup', 150)),                   # USDA feta, crumbled: 1 cup = 150 g
    ('mozzarella', ('oz',)), ("goat's cheese", ('oz',)), ('smoked salmon', ('oz',)), ('chorizo', ('oz',)),
    ('cooked ham', ('cup', 140)),             # USDA ham, chopped: 1 cup = 140 g
    ('spinach', ('cup', 30)),                 # USDA spinach, raw: 1 cup = 30 g
    ('onion', ('cup', 160)),                  # USDA onion, chopped: 1 cup = 160 g
    ('tomato, deseeded', ('cup', 180)),       # USDA tomato, chopped: 1 cup = 180 g
    ('pepper, in strips', ('cup', 92)),       # USDA sweet pepper, sliced: 1 cup = 92 g
    ('pepper, diced', ('cup', 149)),          # USDA sweet pepper, chopped: 1 cup = 149 g
    ('mince', ('oz',)), ('guanciale', ('oz',)), ('pancetta', ('oz',)), ('spaghetti', ('oz',)),
    ('vanilla extract', ('tsp', 4.2)),        # USDA FoodData Central: 1 tsp = 4.2 g
    # cookie post (8 Dec 2026): King Arthur ingredient weight chart unless marked USDA or label
    ('plain (all-purpose) flour', ('cup', 120)),  # King Arthur all-purpose flour: 1 cup = 120 g
    # burger post (8 Dec 2026): USDA FoodData Central household measures unless marked
    ('burger sauce', ('tsp', 5.0)),           # like mayonnaise / ketchup: 1 tbsp = 15 g (estimate)
    ('fresh mint', ('cup', 25)),              # USDA spearmint, fresh: 2 tbsp = 3.2 g
    ('ground cumin', ('tsp', 2.1)),           # USDA cumin, ground: 1 tsp = 2.1 g
    ('ground coriander', ('tsp', 1.8)),       # USDA coriander seed, ground: 1 tsp = 1.8 g
    ('green pesto', ('tsp', 5.33)),           # pesto, label: 1 tbsp = 16 g (estimate)
    ('fresh breadcrumbs', ('cup', 45)),       # USDA bread crumbs, soft: 1 cup = 45 g
    ('buffalo hot sauce', ('tsp', 4.7)),      # USDA hot pepper sauce: 1 tsp = 4.7 g
    ('fresh sage', ('tsp', 0.7)),             # USDA sage, fresh, chopped: 1 tsp = 0.7 g
    ('cranberry sauce', ('cup', 277)),        # USDA cranberry sauce: 1 cup = 277 g
    ('brie', ('oz',)), ('halloumi', ('oz',)), ('salmon fillets', ('oz',)),   # weighed cheese and fish: oz
    ('gochujang', ('tsp', 6.3)),              # label: 1 tbsp = 19 g
    ('fresh dill', ('cup', 9)),               # USDA dill weed, fresh: 1 cup sprigs = 8.9 g
    ('sweet chilli sauce', ('tsp', 6.7)),     # label: 1 tbsp = 20 g
    ('tinned black beans', ('cup', 172)), ('black beans, drained', ('cup', 172)),  # USDA black beans, canned, drained: 1 cup = 172 g
    ('tinned sweetcorn', ('cup', 164)),       # USDA corn, canned, drained: 1 cup = 164 g
    ('chipotle paste', ('tsp', 5.3)),         # label: 1 tbsp = 16 g
    # salad dressing post (8 Dec 2026): USDA FoodData Central household measures
    ('fine sea salt', ('tsp', 6.0)),          # USDA salt, table: 1 tsp = 6 g (fine salt, not flakes)
    ('balsamic vinegar', ('tsp', 5.3)),       # USDA balsamic: 1 tbsp = 16 g
    ('white wine vinegar', ('tsp', 5.0)), ('red wine vinegar', ('tsp', 5.0)), ('cider vinegar', ('tsp', 5.0)),
    ('rice vinegar', ('tsp', 5.0)),           # USDA vinegar: 1 tbsp = 15 g
    ('dijon mustard', ('tsp', 5.0)), ('wholegrain mustard', ('tsp', 5.0)),  # USDA mustard, prepared: 1 tsp = 5 g
    ('mayonnaise', ('tsp', 4.6)),             # USDA mayonnaise: 1 tbsp = 13.8 g
    ('worcestershire', ('tsp', 5.7)),         # USDA Worcestershire sauce: 1 tsp = 5.7 g
    ('blue cheese', ('cup', 135)),            # USDA blue cheese, crumbled: 1 cup = 135 g
    ('tomato ketchup', ('tsp', 5.67)),        # USDA catsup: 1 tbsp = 17 g
    ('gherkins', ('cup', 143)),               # USDA pickles, chopped: 1 cup = 143 g
    ('smoked paprika', ('tsp', 2.3)),         # USDA paprika: 1 tsp = 2.3 g
    ('tahini', ('tsp', 5.0)),                 # USDA tahini: 1 tbsp = 15 g
    ('maple syrup', ('tsp', 6.67)),           # USDA maple syrup: 1 tbsp = 20 g
    ('toasted sesame oil', ('tsp', 4.5)),     # USDA sesame oil: 1 tbsp = 13.6 g
    ('fresh ginger', ('tsp', 2.0)),           # USDA ginger root: 1 tsp = 2 g
    ('white miso', ('tsp', 5.7)),             # USDA miso: 1 tbsp = 17 g
    ('light brown soft sugar', ('cup', 213, 'packed')), ('dark brown soft sugar', ('cup', 213, 'packed')),  # brown sugar, packed (cookie r1#1, r2#6)
    ('baking powder', ('tsp', 4.0)),          # King Arthur baking powder: 1 tsp = 4 g
    ('bicarbonate of soda', ('tsp', 6.0)),    # King Arthur baking soda: 1 tsp = 6 g
    ('rolled oats', ('cup', 89)),             # King Arthur old-fashioned rolled oats: 1 cup = 89 g
    ('raisins', ('cup', 149)),                # King Arthur raisins, packed: 1 cup = 149 g
    ('ground cinnamon', ('tsp', 2.3)),        # King Arthur cinnamon: 1 tbsp = 7 g
    ('ground ginger', ('tsp', 1.8)),          # USDA spices, ginger, ground: 1 tsp = 1.8 g
    ('black treacle', ('tsp', 7.0)), ('molasses', ('tsp', 7.0)),  # King Arthur molasses: 1 tbsp = 21 g
    ('salted butter', ('cup', 227)),          # as butter; listed before 'salt' (cookie post: 'Salted' matched salt)
    ('red food colouring', ('tsp', 5.0)),     # gel colouring: 1 tsp = 5 g (label)
    ('soft caramel', ('oz',)),                # weighed sweets: oz
    ('freeze-dried', ('oz',)),                # freeze-dried fruit is light and uneven by volume: oz
    ('dried cranberries', ('cup', 113)),      # King Arthur dried cranberries: 1 cup = 113 g
    ('pecans, chopped', ('cup', 113)),        # King Arthur pecans, diced: 1 cup = 113 g
    ('hazelnuts, chopped', ('oz',)),          # weighed nuts: oz
    ('digestives', ('cup', 99)),              # King Arthur graham cracker crumbs: 1 cup = 99 g
    ('mini marshmallows', ('cup', 50)),       # USDA marshmallows, miniature: 1 cup = 50 g
    ('choc hazelnut spread', ('tsp', 6.17)), # label: 2 tbsp = 37 g
    ('speculoos spread', ('tsp', 5.33)),      # label (cookie butter): 2 tbsp = 32 g
    ('sandwich cookies', ('oz',)),            # weighed, crushed: oz (about 11 g a cookie)
    ('strawberries', ('cup', 152)),           # USDA: 1 cup halves = 152 g
    ('cherries', ('cup', 154)),               # USDA: 1 cup sweet cherries, pitted = 154 g
    ('buttermilk', ('cup', 245)),
    ('condensed milk', ('cup', 306)),
    ('evaporated milk', ('cup', 252)),
    ('icing sugar', ('cup', 113)), ('powdered sugar', ('cup', 113)), ("confectioners' sugar", ('cup', 113)),
    ('brown sugar', ('cup', 213)),
    ('cocoa', ('cup', 84)),
    ('cornflour', ('cup', 112)), ('cornstarch', ('cup', 112)),
    ('plain flour', ('cup', 120)), ('all-purpose flour', ('cup', 120)),
    ('honey', ('cup', 336)),
    ('egg', None),
    ('gelatin', ('tsp', 2.9)),
    ('salt', ('tsp', 2.7)),
    ('matcha', ('tsp', 2.0)),
    ('lemon juice', ('cup', 224)), ('lime juice', ('cup', 224)),
    ('pistachio paste', ('cup', 312)),
    ('pistachio', ('cup', 120)),
    ('desiccated coconut', ('cup', 85)),
    ('coconut chips', ('cup', 60)),
    ('coconut milk', ('cup', 241)),
    ('chocolate coffee beans', None),
    ('choc coffee beans', None),
    ('chocolate', ('oz',)),
    ('choc', ('oz',)),                        # short form of chocolate in long names
    ('butter', ('cup', 227)),
    ('purée', ('cup', 250)),
    ('passion fruit pulp', ('cup', 240)),
    ('raspberries', ('cup', 120)),
    ('blueberries', ('cup', 155)),
    ('cream', ('cup', 238)),
    ('milk', ('cup', 244)),
    ('espresso', ('cup', 237)),
    ('water', ('cup', 237)),
    ('sugar', ('cup', 200)),
]
CUP_FRACS = [Fraction(0), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(3, 4)]
TSP_STEPS = [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1), Fraction(5, 4), Fraction(3, 2), Fraction(7, 4), Fraction(2),
             Fraction(5, 2), Fraction(11, 4)]
GLYPH = {Fraction(1, 4): '¼', Fraction(1, 3): '⅓', Fraction(1, 2): '½', Fraction(2, 3): '⅔', Fraction(3, 4): '¾'}


def num(f):
    whole, part = int(f), f - int(f)
    if part == 0:
        return str(whole)
    g = GLYPH.get(part)
    if g is None:
        return f'{float(f):g}'
    return f'{whole}{g}' if whole else g


def plural(n, unit):
    return unit + ('s' if unit == 'cup' and n > 1 else '')


def spoons(tsp_total):
    """Best cups / tbsp / tsp expression for a number of teaspoons: as few terms as reads naturally in a US kitchen,
    error usually within 5% (never more than 8% unless nothing closer exists)."""
    best = None
    for wc in range(0, int(tsp_total // TSP_PER_CUP) + 2):
        for cf in CUP_FRACS:
            cups = wc + cf
            if cups and cups < Fraction(1, 4):
                continue
            for tb in range(0, 4):
                for ts in TSP_STEPS:
                    v = cups * TSP_PER_CUP + tb * 3 + ts
                    if v == 0:
                        continue
                    err = abs(float(v) - tsp_total) / tsp_total
                    merged = not cups and tb >= 1 and ts == Fraction(3, 2)       # shown as "1½ tbsp"
                    terms = (cups > 0) + (1 if merged else (tb > 0) + (ts > 0))
                    score = terms + 20 * err
                    if terms >= 3:
                        score += 1
                    if not merged and ts.denominator > 1 and (cups or tb):
                        score += 0.4                                            # avoid "+ ½ tsp" tails
                    if ts.denominator == 4:
                        score += 0.3                                            # quarter teaspoons last
                    if err > 0.08:
                        score += 5
                    if tsp_total >= 12 and not cups:
                        score += 1                                              # a quarter cup or more: use cups
                    if best is None or score < best[0]:
                        best = (score, cups, tb, ts, err, merged)
    _, cups, tb, ts, err, merged = best
    if merged:
        return f'{tb}½ tbsp', err
    parts = []
    if cups:
        parts.append(f'{num(cups)} {plural(cups, "cup")}')
    if tb:
        parts.append(f'{tb} tbsp')
    if ts:
        parts.append(f'{num(ts)} tsp')
    return ' + '.join(parts), err


def us_measure(name, uk):
    """US measure for one ingredient line, or the UK text itself for counts and 'to finish'."""
    ml = re.match(r'^(\d+(\.\d+)?)\s?ml$', uk.strip())
    if ml:                                # a volume (frying oil, fried chicken post): US cups by volume, 1 cup = 236.6 ml
        return us_measure('water', f'{float(ml.group(1)) * 237 / 236.6:.0f} g')
    m = re.match(r'^(\d+(\.\d+)?)\s?g$', uk.strip())
    if not m:
        return uk, 0.0
    g = float(m.group(1))
    low = name.lower()
    # E158: density keys match at a word start - 'salt' must not match 'unsalted butter' (omelette post, 8 Dec 2026)
    # the most specific (longest) matching key wins, whatever its place in the list (burger r1#1: 'coriander' fresh
    # leaves matched before 'ground coriander')
    hits = [(k, r) for k, r in DENSITY if re.search(r'(?<![a-z])' + re.escape(k), low)]
    if hits:                              # a longer key that contains the first match's key is more specific
        first = hits[0][0]
        rule = max((h for h in hits if first in h[0]), key=lambda h: len(h[0]))[1]
    else:
        rule = 'missing'
    if rule == 'missing':
        raise KeyError(f'no US density for "{name}": add it to DENSITY with a source')
    if rule is None:
        return uk, 0.0
    if rule[0] == 'oz':
        oz = g / 28.35
        q = round(oz * 4) / 4
        if q >= 16:                       # 1 lb and over: pounds and whole ounces (450 g mince = 1 lb)
            q = round(oz)
            lb, rest = divmod(int(q), 16)
            return (f'{lb} lb' + (f' {rest} oz' if rest else '')), abs(q - oz) / oz
        return f'{num(Fraction(q).limit_denominator(4))} oz', abs(q - oz) / oz
    # catalogue E212 (cheesecake r1#1-3): every unit has its own branch; an unknown unit raises instead of being read as
    # grams per cup (a 'tbsp' row was read as per cup: 150 g lemon curd came out as 7½ cups)
    if rule[0] == 'each':                 # E214 (cheesecake r2#1): items kept whole get a count, not a volume
        return f'about {round(g / rule[1])}', 0.0
    per_tsp = {'tsp': 1, 'tbsp': 3, 'cup': TSP_PER_CUP}
    if rule[0] not in per_tsp:
        raise ValueError(f'unknown density unit {rule[0]!r} for {name!r}')
    tsp = g / rule[1] * per_tsp[rule[0]]
    us, err = spoons(tsp)
    if len(rule) > 2 and 'cup' in us:     # brown sugar is measured packed (cookie r2#6)
        tbsp = tsp / 3                    # '½ cup + 1 tbsp packed' overflows the column: a whole tbsp count fits
        if '+' in us and abs(tbsp - round(tbsp)) < 0.15:
            us = f'{round(tbsp)} tbsp'
        us += f' {rule[2]}'
    return us, err


def fill(path):
    p = Path(path)
    before = json.loads(p.read_text())
    c = json.loads(p.read_text())
    for r in c['recipes']:
        for key in ('base', 'sauce'):
            r[key] = [[n, uk, us_measure(n, uk)[0]] for n, uk, *_ in r[key]]
    if c == before:                     # never rewrite an unchanged file: its sha256 is what precheck and reviews check
        print('unchanged', path)
        return
    p.write_text(json.dumps(c, indent=2, ensure_ascii=False))   # the content files' own format (catalogue E128)
    print('filled', path)


def show(path):
    c = json.loads(Path(path).read_text())
    for r in c['recipes']:
        for n, uk, *rest in r['base'] + r['sauce']:
            us, err = us_measure(n, uk)
            stored = rest[0] if rest else '-'
            flag = '' if stored == us else f'   (stored: {stored})'
            print(f"{r['n']} {n:28s} {uk:>8s} | {us:<18s} {err * 100:4.1f}%{flag}")


if __name__ == '__main__':
    {'fill': fill, 'show': show}[sys.argv[1]](sys.argv[2])
