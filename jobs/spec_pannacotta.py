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

FLAVOURS = [
    ('02_chocolate', 'a dark chocolate panna cotta with a smooth, satin (not shiny) cocoa-brown surface, no vanilla specks',
     'glossy dark chocolate sauce', 'a few delicate dark chocolate curls and a pinch of flaky sea salt.'),
    ('03_pistachio', 'a pistachio panna cotta in a soft, muted, natural pistachio green, satin-smooth, no black specks',
     'pale green pistachio cream sauce', 'a small neat pile of roughly chopped pistachio nuts: irregular green and pale-yellow shards with a little purple-brown skin, clearly chopped nuts.'),
    ('04_espresso', 'an espresso panna cotta in a soft cafe-au-lait coffee colour, satin-smooth, no specks',
     'glossy dark espresso caramel sauce', 'three roasted coffee beans and a light dusting of cocoa powder.'),
    ('05_coconut', 'a coconut panna cotta, pure snow white, satin-smooth, no specks',
     'glossy pale golden coconut caramel sauce', 'three large curled golden toasted coconut chips and a little fine lime zest.'),
    ('06_mango', 'a mango panna cotta in a soft pastel mango yellow, satin-smooth, no specks',
     'glossy bright orange mango coulis', 'three small neat cubes of fresh mango and one tiny mint leaf.'),
    ('07_matcha', 'a matcha panna cotta in a soft natural matcha green, satin-smooth, no specks',
     'glossy deep green matcha sauce', 'a fine dusting of matcha powder and a small shard of white chocolate.'),
    ('08_raspberry', 'a raspberry panna cotta in a soft natural raspberry pink, satin-smooth, completely free of black specks',
     'glossy ruby-red raspberry coulis', 'two fresh raspberries and one tiny mint leaf.'),
    ('09_passionfruit', 'a passion fruit panna cotta, ivory white, satin-smooth, no specks',
     'glossy golden-yellow passion fruit sauce dotted with black passion fruit seeds',
     'a small dollop of glossy passion fruit pulp with its black seeds sitting on top of the dome, and no spoon.'),
    ('10_blueberry', 'a wild blueberry panna cotta in a soft natural lilac-purple, satin-smooth, no specks',
     'glossy deep violet blueberry compote with a few whole blueberries',
     'a few fresh blueberries with a natural bloom and one tiny mint leaf.'),
]

spec = {
    'masters': [{'name': f'01_vanilla_s{s}', 'prompt': master_prompt(VANILLA, V_SAUCE, V_GARNISH), 'w': CARD[0],
                 'h': CARD[1], 'seed': s} for s in (7, 23, 51)],
    'covers': [{'name': f'cover_s{s}', 'prompt': master_prompt(VANILLA, V_SAUCE, V_GARNISH, COVER_EXTRA), 'w': COVER[0],
                'h': COVER[1], 'seed': s} for s in (7, 23, 51, 88)],
    'edits': {'from': sys.argv[2] if len(sys.argv) > 2 else '01_vanilla_s7', 'keep': KEEP,
              'items': [{'name': n, 'prompt': edit_prompt(d, s, g)} for n, d, s, g in FLAVOURS]},
}
json.dump(spec, open(sys.argv[1], 'w'), indent=1)
print('masters', len(spec['masters']), 'covers', len(spec['covers']), 'edits', len(spec['edits']['items']))
print(spec['edits']['items'][0]['prompt'] + ' ' + KEEP)
