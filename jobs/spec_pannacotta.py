"""Build the spec for the first full set: 10 panna cotta variations in the house style."""
import json
import sys
from house_style import CARD, COVER, KEEP, edit_prompt, master_prompt

VANILLA = ('a single vanilla bean panna cotta unmoulded from a smooth dome mould, ivory with fine black vanilla seed '
           'flecks, satin-smooth with a gentle natural wobble')
V_SAUCE = 'amber salted caramel sauce'
V_GARNISH = ('a thin shard of golden caramel brittle standing upright at an angle and a few flakes of sea salt.')
# House rule (Albert, 7 Dec 2026): covers show the whole dessert - no spoon, no bite taken.
COVER_EXTRA = 'The dessert is whole and untouched, with no spoon or cutlery anywhere in the frame.'

FLAVOURS = [  # v3 (7 Dec 2026): photo plans written from the recipes after the first independent review
    ('02_chocolate', 'a dark chocolate panna cotta with a smooth, satin cocoa-brown surface and a perfectly even colour',
     'glossy dark chocolate sauce',
     'a few small, thin, loosely curled dark chocolate shavings, as made with a vegetable peeler, and a pinch of flaky sea salt.'),
    ('03_pistachio', 'a pistachio panna cotta in a soft, muted, natural pistachio green with a perfectly smooth, even colour',
     'pale green pistachio cream sauce',
     'a small scatter of roughly chopped pistachio nuts, about a teaspoon: irregular green and pale-yellow shards with a little purple-brown skin.'),
    ('04_espresso', 'an espresso panna cotta in a soft cafe-au-lait coffee colour with a perfectly smooth, even colour',
     'glossy dark espresso caramel sauce',
     'exactly three smooth, glossy, dark chocolate-coated coffee beans and a light dusting of cocoa powder.'),
    ('05_coconut', 'a coconut panna cotta, pure snow white, satin-smooth with a perfectly even colour',
     'glossy pale golden coconut caramel sauce',
     'three or four flat, thin, gently curved toasted coconut chips, golden-brown at the edges, leaning on the top, and a few fine threads of bright green lime zest.'),
    ('06_mango', 'a mango panna cotta in a soft pastel mango yellow with a perfectly smooth, even colour',
     'glossy bright orange mango coulis', 'three small neat cubes of fresh mango and one tiny mint leaf.'),
    ('07_matcha', 'a matcha panna cotta in a soft natural matcha green with a perfectly smooth, even colour',
     'glossy deep green matcha sauce',
     'a light dusting of matcha powder and one thin, irregular, snapped shard of plain white chocolate.'),
    ('08_raspberry', 'a raspberry panna cotta in a soft natural raspberry pink with a perfectly smooth, even, uniform colour',
     'glossy ruby-red raspberry coulis', 'two fresh raspberries and one tiny mint leaf.'),
    ('09_passionfruit', 'a passion fruit panna cotta, ivory white, satin-smooth with a perfectly even colour',
     'glossy golden-yellow passion fruit sauce dotted with black passion fruit seeds',
     'a small dollop of glossy passion fruit pulp with its black seeds sitting on top of the dome, and no spoon.'),
    ('10_blueberry', 'a wild blueberry panna cotta in a soft natural lilac-purple with a perfectly smooth, even, uniform colour',
     'glossy deep violet blueberry compote with a few whole blueberries',
     'a few fresh wild blueberries with a natural bloom and one tiny mint leaf.'),
]

spec = {
    'masters': [{'name': f'01_vanilla_s{s}', 'prompt': master_prompt(VANILLA, V_SAUCE, V_GARNISH), 'w': CARD[0],
                 'h': CARD[1], 'seed': s} for s in (7, 23, 51)],
    'covers': [{'name': f'cover_s{s}', 'prompt': master_prompt(VANILLA, V_SAUCE, V_GARNISH, COVER_EXTRA), 'w': COVER[0],
                'h': COVER[1], 'seed': s} for s in (7, 23, 51, 88)],
    'edits': {'from': '01_vanilla_s7', 'keep': KEEP,
              'items': [{'name': n, 'prompt': edit_prompt(d, s, g)} for n, d, s, g in FLAVOURS]},
}
if '--edits-only' in sys.argv:          # re-edit from an approved master, several seeds per flavour
    seeds = [int(x) for x in sys.argv[sys.argv.index('--seeds') + 1].split(',')] if '--seeds' in sys.argv else [0]
    spec = {'edits': {'from': spec['edits']['from'], 'keep': KEEP,
                      'items': [dict(it, name=f"{it['name']}_s{sd}", seed=sd) for it in spec['edits']['items'] for sd in seeds]}}
json.dump(spec, open(sys.argv[1], 'w'), indent=1)
print('masters', len(spec.get('masters', [])), 'covers', len(spec.get('covers', [])), 'edits', len(spec['edits']['items']))
print(spec['edits']['items'][0]['prompt'] + ' ' + KEEP)
