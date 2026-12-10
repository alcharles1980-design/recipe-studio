"""Retake for the fried chicken post: friedchicken_v1 drew bone-in drumsticks for boneless thigh cards (E198). Same
dishes, wording for irregular boneless pieces with no bones. Usage: python spec_friedchicken_boneless.py OUT.json"""
import json
import sys
from house_style import CARD, COVER, fried_chicken_master_prompt as mp
from spec_friedchicken import FLAVOURS, COVER_EXTRA

BONELESS = ('The pieces are irregular boneless chunks, like large chicken nuggets or tenders, each about 4 cm across, '
            'solid crispy coating all over, no bones and no drumsticks anywhere.')
spec = {
    'masters': [{'name': f'{n}_b_s{s}', 'prompt': mp(d, c + ' ' + (BONELESS if n != '04_buffalo' else ''), dp, g),
                 'w': CARD[0], 'h': CARD[1], 'seed': s}
                for n, d, c, dp, g in FLAVOURS if n != '04_buffalo' for s in (7, 23)],
    'covers': [{'name': f'cover_{n[3:]}_b_s{s}', 'prompt': mp(d, c + ' ' + BONELESS, dp, g, COVER_EXTRA), 'w': COVER[0],
                'h': COVER[1], 'seed': s} for n, d, c, dp, g in FLAVOURS if n in ('01_southern', '02_korean') for s in (7, 23)],
}
if __name__ == '__main__':
    json.dump(spec, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
    print('masters', len(spec['masters']), 'covers', len(spec['covers']))
