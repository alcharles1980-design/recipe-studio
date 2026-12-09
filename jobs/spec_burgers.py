"""Spec for the burger post (D54-D56): an open burger on the gold-rim plate, patties cooked through. One Z-Image master
per burger on 3 seeds plus 4 covers. Usage: python spec_burgers.py OUT.json"""
import json
import sys
from house_style import CARD, COVER, burger_master_prompt as mp

COVER_EXTRA = 'Everything is fresh and untouched, with no fork, knife or cutlery anywhere in the frame.'
FLAVOURS = [  # name, burger, the patty, the toppings
    ('01_smash', 'a classic smashed beef burger', 'The beef patty is thin and wide with deeply browned crispy lacy edges.',
     'On top: a slice of melted orange cheddar, a few thin pickle slices and a little burger sauce.'),
    ('02_bacon', 'a bacon cheeseburger', 'The thick beef patty is deeply browned all over.',
     'On top: a slice of melted cheddar and two crisp rashers of streaky bacon.'),
    ('03_bluecheese', 'a blue cheese stuffed beef burger', 'The thick browned beef patty has a little blue cheese melting out of one side.',
     'On top: a few dark red caramelised onions and some rocket leaves.'),
    ('04_lambfeta', 'a lamb and feta burger', 'The thick browned lamb patty is flecked with green mint.',
     'On top: crumbled white feta, thin slices of red onion and a few cucumber slices.'),
    ('05_kofta', 'a spiced lamb kofta burger', 'The thick browned lamb patty is flecked with spices and herbs.',
     'On top: a spoonful of white yogurt sauce, a little shredded lettuce and a few pomegranate seeds.'),
    ('06_chickenpesto', 'a chicken pesto burger', 'The thick golden chicken patty is flecked with green herbs.',
     'On top: a spoonful of green basil pesto, a slice of mozzarella and two slices of red tomato.'),
    ('07_buffalo', 'a buffalo chicken burger', 'The thick golden chicken patty is glazed with glossy orange-red buffalo hot sauce.',
     'On top: crunchy pale green celery-flecked slaw and a few crumbs of blue cheese.'),
    ('08_turkey', 'a turkey and cranberry burger', 'The thick golden turkey patty is flecked with herbs.',
     'On top: a spoonful of glossy deep red cranberry sauce and a slice of melted brie.'),
    ('09_porkapple', 'a pork and apple burger', 'The thick golden-brown pork patty is flecked with sage.',
     'On top: thin slices of green apple and a little wholegrain mustard mayonnaise.'),
    ('10_korean', 'a Korean barbecue pork burger', 'The thick pork patty is glazed with a glossy dark red gochujang barbecue sauce.',
     'On top: crisp pale kimchi-style slaw, sliced spring onion and a sprinkle of sesame seeds.'),
    ('11_salmon', 'a salmon and dill burger', 'The thick golden salmon patty shows flakes of pink cooked salmon and green dill.',
     'On top: a spoonful of white lemon dill sauce, a few cucumber ribbons and a sprig of dill.'),
    ('12_thaiprawn', 'a Thai prawn burger', 'The thick golden patty of chopped prawns is flecked with coriander and chilli.',
     'On top: a little sweet chilli sauce, crunchy carrot and cucumber matchsticks and a few coriander leaves.'),
    ('13_blackbean', 'a black bean and chipotle burger', 'The thick dark brown black bean patty shows whole beans and sweetcorn kernels.',
     'On top: slices of ripe avocado, a little smoky chipotle mayonnaise and a few red onion rings.'),
    ('14_halloumi', 'a halloumi and mushroom burger',
     'A whole grilled portobello mushroom cap with a thick slice of golden griddled halloumi cheese on top, with dark grill marks.',
     'On top: a few roasted red pepper strips and some rocket leaves.'),
    ('15_falafel', 'a chickpea falafel burger', 'The thick crisp golden-brown falafel patty is flecked with green herbs inside.',
     'On top: a drizzle of creamy tahini sauce, a little shredded lettuce and a few slices of tomato.'),
]
spec = {
    'masters': [{'name': f'{n}_s{s}', 'prompt': mp(b, p, t), 'w': CARD[0], 'h': CARD[1], 'seed': s}
                for n, b, p, t in FLAVOURS for s in (7, 23, 51)],
    'covers': [{'name': f'cover_{n[3:]}_s{s}', 'prompt': mp(b, p, t, COVER_EXTRA), 'w': COVER[0], 'h': COVER[1], 'seed': s}
               for n, b, p, t in FLAVOURS if n in ('02_bacon', '13_blackbean') for s in (7, 23)],
}

if __name__ == '__main__':
    json.dump(spec, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
    print('masters', len(spec['masters']), 'covers', len(spec['covers']))
