"""Retakes after review round 1 (8 Dec 2026): red prawn with peeled prawns (round 1 drew head-on prawns) and panang
with Thai basil (the round 1 leaf read as a lime leaf). Usage: python spec_thaicurry_retake.py OUT.json"""
import json
import sys
from house_style import CARD, curry_master_prompt as mp

RETAKES = [
    ('04_panang', 'a Thai panang beef curry in a thick glossy deep orange-red coconut sauce',
     'Thin slices of tender beef show in the thick sauce, with a swirl of white coconut cream on top.',
     'a few small fresh Thai basil leaves on the curry.'),
    ('08_redprawn', 'a Thai red prawn and pineapple curry in a glossy orange-red coconut sauce',
     'Plump peeled pink king prawns, headless, curled, each with only its small red tail shell, and golden pineapple '
     'chunks show in the sauce.',
     'two thin round slices of red chilli and a few coriander leaves on the curry.'),
]
spec = {'masters': [{'name': f'{n}_r_s{s}', 'prompt': mp(c, sh, g), 'w': CARD[0], 'h': CARD[1], 'seed': s}
                    for n, c, sh, g in RETAKES for s in (7, 23, 51, 88)]}

if __name__ == '__main__':
    json.dump(spec, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
    print('masters', len(spec['masters']))
