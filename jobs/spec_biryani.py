"""Spec for the biryani post (D33-D36): 12 biryanis as mounds on the gold-rim plate. One Z-Image master per flavour on
3 seeds (the omelette lesson: per-flavour masters keep a natural texture and card 01's framing), plus 4 covers.
Usage: python spec_biryani.py OUT.json"""
import json
import sys
from house_style import CARD, COVER, biryani_master_prompt as mp

COVER_EXTRA = 'The dish is whole and untouched, with no fork, spoon or cutlery anywhere in the frame.'
FLAVOURS = [  # name, dish, what shows in the rice, garnish on top
    ('01_chicken', 'a chicken biryani', 'Tender pieces of golden spiced chicken show between the rice grains.',
     'a few fresh coriander leaves.'),
    ('02_lamb', 'a lamb biryani', 'Tender chunks of dark spiced lamb show between the rice grains.',
     'a few small fresh mint leaves.'),
    ('03_keema', 'a keema biryani', 'Spiced browned lamb mince and bright green peas show between the rice grains.',
     'four thin round slices of fresh green chilli.'),
    ('04_prawn', 'a prawn biryani', 'Plump pink cooked king prawns show between the rice grains.',
     'one small lemon wedge resting at the side of the mound.'),
    ('05_fish', 'a fish biryani', 'Large tender flakes of white fish in golden spices show between the rice grains.',
     'a few crisp, glossy, dark green fried curry leaves.'),
    ('06_egg', 'an egg biryani', 'Two halved hard-boiled eggs with yellow yolks sit in the rice.',
     'a few thin rings of raw red onion.'),
    ('07_paneer', 'a paneer biryani', 'Golden cubes of paneer cheese show between the rice grains.',
     'a small scatter of toasted flaked almonds.'),
    ('08_vegetable', 'a vegetable biryani', 'Diced carrot, green peas and green beans show between the rice grains.',
     'a small scatter of whole golden toasted cashew nuts.'),
    ('09_mushroom', 'a mushroom biryani', 'Golden quartered chestnut mushrooms show between the rice grains.',
     'a small pinch of thinly sliced green spring onion.'),
    ('10_chickpea', 'a chickpea biryani', 'Golden spiced chickpeas show between the rice grains.',
     'a small scatter of glossy red pomegranate seeds.'),
    ('11_kolkata', 'a Kolkata-style chicken biryani', 'Pieces of spiced chicken show between the rice grains.',
     'one halved golden potato and one halved hard-boiled egg resting on top.'),
    ('12_beef', 'a beef biryani', 'Tender chunks of dark spiced beef show between the rice grains.',
     'four thin round slices of fresh red chilli.'),
]
spec = {
    'masters': [{'name': f'{n}_s{s}', 'prompt': mp(d, sh, g), 'w': CARD[0], 'h': CARD[1], 'seed': s}
                for n, d, sh, g in FLAVOURS for s in (7, 23, 51)],
    'covers': [{'name': f'cover_s{s}', 'prompt': mp(FLAVOURS[0][1], FLAVOURS[0][2], FLAVOURS[0][3], COVER_EXTRA),
                'w': COVER[0], 'h': COVER[1], 'seed': s} for s in (7, 23, 51, 88)],
}

if __name__ == '__main__':
    json.dump(spec, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
    print('masters', len(spec['masters']), 'covers', len(spec['covers']))
