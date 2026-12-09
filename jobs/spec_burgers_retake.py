"""Retakes after burgers_v1 (8 Dec 2026): the model drew a beef patty for buffalo chicken, salmon, Thai prawn and
halloumi, and the smash patty was thick. Each patty is now described by its own colour and texture (positive wording).
Usage: python spec_burgers_retake.py OUT.json"""
import json
import sys
from house_style import CARD, burger_master_prompt as mp

RETAKES = [
    ('01_smash', 'a classic smashed beef burger',
     'The beef patty is very thin and wide, pressed flat, wider than the bun, with deeply browned, crispy, lacy frilled edges.',
     'On top: a slice of melted orange cheddar, a few thin pickle slices and a little burger sauce.'),
    ('07_buffalo', 'a buffalo chicken burger',
     'The patty is a thick round chicken patty, pale golden with a creamy white inside, glazed all over with glossy '
     'orange-red buffalo hot sauce.',
     'On top: crunchy pale green celery-flecked slaw and a few crumbs of blue cheese.'),
    ('11_salmon', 'a salmon and dill burger',
     'The patty is a thick round salmon fishcake patty, golden brown on the outside, its side showing pale coral-pink '
     'cooked salmon flecked with green dill.',
     'On top: a spoonful of white lemon dill sauce, a few cucumber ribbons and a sprig of dill.'),
    ('12_thaiprawn', 'a Thai prawn burger',
     'The patty is a thick round prawn patty made from finely chopped prawns, golden brown on the outside, its side '
     'showing pale pink and white prawn flecked with green coriander and red chilli.',
     'On top: a little sweet chilli sauce, crunchy carrot and cucumber matchsticks and a few coriander leaves.'),
    ('14_halloumi', 'a halloumi and portobello mushroom burger',
     'In place of a meat patty, a whole large grilled portobello mushroom cap, dark brown and glossy, sits on the bun, '
     'with a thick slab of golden griddled halloumi cheese with dark grill marks on top of the mushroom.',
     'On top: a few roasted red pepper strips and some rocket leaves.'),
]
spec = {'masters': [{'name': f'{n}_r_s{s}', 'prompt': mp(b, p, t), 'w': CARD[0], 'h': CARD[1], 'seed': s}
                    for n, b, p, t in RETAKES for s in (7, 23, 51, 88)]}

if __name__ == '__main__':
    json.dump(spec, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
    print('masters', len(spec['masters']))
