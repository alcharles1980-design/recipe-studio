"""Colourful cover options for the dressing post (Albert, D52): Greek and raspberry, 4 seeds each.
Usage: python spec_dressings_covers.py OUT.json"""
import json
import sys
from house_style import COVER, dressing_master_prompt as mp
from spec_dressings import FLAVOURS, COVER_EXTRA

PICK = [f for f in FLAVOURS if f[0] in ('13_raspberry', '14_greek')]
spec = {'covers': [{'name': f'cover_{n[3:]}_s{s}', 'prompt': mp(d, sl, COVER_EXTRA), 'w': COVER[0], 'h': COVER[1], 'seed': s}
                   for n, d, sl in PICK for s in (7, 23, 51, 88)]}

if __name__ == '__main__':
    json.dump(spec, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
    print('covers', len(spec['covers']))
