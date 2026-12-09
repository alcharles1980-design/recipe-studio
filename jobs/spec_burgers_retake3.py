"""Card 11 swapped to Mushroom & Swiss beef (Albert, D58, 8 Dec 2026). Usage: python spec_burgers_retake3.py OUT.json"""
import json
import sys
from house_style import CARD, burger_master_prompt as mp

RETAKES = [
    ('11_mushroomswiss', 'a mushroom and Swiss cheese beef burger', 'The thick beef patty is deeply browned all over.',
     'On top: a slice of melted pale yellow Swiss cheese and a generous spoonful of glossy golden-brown sauteed sliced '
     'mushrooms with a few thyme leaves.'),
]
spec = {'masters': [{'name': f'{n}_s{s}', 'prompt': mp(b, p, t), 'w': CARD[0], 'h': CARD[1], 'seed': s}
                    for n, b, p, t in RETAKES for s in (7, 23, 51, 88)]}

if __name__ == '__main__':
    json.dump(spec, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
    print('masters', len(spec['masters']))
