"""Retake 2 after review r1 (8 Dec 2026): the salmon patty read as raw (translucent) at 2x, with two top buns and a
lemon slice. Usage: python spec_burgers_retake2.py OUT.json"""
import json
import sys
from house_style import CARD, burger_master_prompt as mp

RETAKES = [
    ('11_salmon', 'a salmon and dill burger',
     'The patty is a thick round salmon fishcake patty, fully cooked, with a crisp golden-brown crust all over; its side '
     'shows matt, opaque, pale pink flaked cooked salmon flecked with green dill.',
     'On top: a spoonful of white yogurt dill sauce, a few cucumber ribbons and one sprig of dill.'),
]
spec = {'masters': [{'name': f'{n}_r2_s{s}', 'prompt': mp(b, p, t), 'w': CARD[0], 'h': CARD[1], 'seed': s}
                    for n, b, p, t in RETAKES for s in (7, 23, 51, 88)]}

if __name__ == '__main__':
    json.dump(spec, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
    print('masters', len(spec['masters']))
