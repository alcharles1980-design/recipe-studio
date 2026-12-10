"""Spec for the couscous post (D65-D67): a loose fluffy mound on the gold-rim plate. One Z-Image master per dish on
3 seeds plus 4 covers. Usage: python spec_couscous.py OUT.json"""
import json
import sys
from house_style import CARD, COVER, couscous_master_prompt as mp

COVER_EXTRA = 'Everything is fresh and untouched, with no spoon, fork or cutlery anywhere in the frame.'
FLAVOURS = [  # name, dish, what shows in the couscous, garnish on top
    ('01_lemonherb', 'a lemon and herb couscous', 'The couscous is pale golden, flecked all through with chopped green parsley and lemon zest.',
     'On top: one thin round slice of lemon and a small sprig of flat-leaf parsley.'),
    ('02_chicken', 'a Moroccan spiced chicken couscous', 'The couscous is golden from warm spices, with golden raisins mixed through.',
     'On top: slices of golden spice-roasted chicken breast and a sprinkle of toasted flaked almonds.'),
    ('03_roastveg', 'a roasted vegetable and feta couscous', 'The couscous has chunks of roasted red pepper, courgette and red onion with caramelised edges.',
     'On top: a scatter of crumbled white feta cheese.'),
    ('04_jewelled', 'a jewelled couscous', 'The couscous is pale golden, with chopped orange dried apricots and bright green pistachios.',
     'On top: a generous scatter of glossy bright red pomegranate seeds.'),
    ('05_harissa', 'a harissa chickpea couscous', 'The couscous is orange-red from harissa, with golden roasted chickpeas mixed through.',
     'On top: one small dollop of thick white Greek yogurt.'),
    ('06_lamb', 'a spiced lamb and apricot couscous', 'The couscous has browned spiced minced lamb and chopped dried apricots mixed through.',
     'On top: a sprinkle of golden toasted pine nuts.'),
    ('07_prawn', 'a garlic chilli prawn couscous', 'The couscous is pale golden, flecked with red chilli and chopped parsley.',
     'On top: four curled pink cooked king prawns with their tails on.'),
    ('08_halloumi', 'a halloumi and mint couscous', 'The couscous has diced cucumber and chopped mint mixed through.',
     'On top: three golden griddled slices of halloumi cheese with dark grill marks and a few small fresh mint leaves.'),
    ('09_tomato', 'a herby tomato and cucumber couscous', 'The couscous has diced red tomato, diced cucumber and plenty of chopped green parsley.',
     'On top: a few small shiny black olives.'),
    ('10_chorizo', 'a chorizo and pepper couscous', 'The couscous is tinged orange, with crisp slices of chorizo and diced red and yellow pepper.',
     'On top: a little pile of thinly sliced green spring onion.'),
    ('11_pesto', 'a pesto and sun-dried tomato couscous', 'The couscous is green from basil pesto, with pieces of dark red sun-dried tomato.',
     'On top: a few fresh green basil leaves and thin shavings of parmesan cheese.'),
]
spec = {
    'masters': [{'name': f'{n}_s{s}', 'prompt': mp(d, sh, g), 'w': CARD[0], 'h': CARD[1], 'seed': s}
                for n, d, sh, g in FLAVOURS for s in (7, 23, 51)],
    'covers': [{'name': f'cover_{n[3:]}_s{s}', 'prompt': mp(d, sh, g, COVER_EXTRA), 'w': COVER[0], 'h': COVER[1], 'seed': s}
               for n, d, sh, g in FLAVOURS if n in ('04_jewelled', '03_roastveg') for s in (7, 23)],
}

if __name__ == '__main__':
    json.dump(spec, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
    print('masters', len(spec['masters']), 'covers', len(spec['covers']))
