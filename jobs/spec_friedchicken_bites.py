"""Retake 2 for the fried chicken post: two runs drew drumsticks for boneless cards. Albert chose to keep boneless and
retake (10 Dec 2026). This run renames each dish as 'bites' / 'nuggets' and describes rounded lumps of meat in crust.
Usage: python spec_friedchicken_bites.py OUT.json"""
import json
import sys
from house_style import CARD, COVER, fried_chicken_master_prompt as mp
from spec_friedchicken import FLAVOURS, COVER_EXTRA

BITES = ('Every piece is a rounded, nugget-shaped lump of juicy chicken thigh fillet completely wrapped in crust, '
         'like large popcorn chicken bites, about 4 cm across.')
RENAME = {'01_southern': 'Southern-style crispy chicken bites', '02_korean': 'Korean crispy chicken bites',
          '03_nashville': 'Nashville hot chicken bites', '05_karaage': 'Japanese karaage chicken nuggets',
          '06_cajun': 'Cajun popcorn chicken bites', '07_garlicherb': 'garlic and herb chicken bites',
          '08_lemonpepper': 'lemon pepper chicken tenders, long flat strips',
          '09_parmesan': 'parmesan crumbed chicken bites', '10_coconut': 'coconut crumbed chicken bites',
          '11_peri': 'peri-peri crispy chicken bites'}
spec = {
    'masters': [{'name': f'{n}_n_s{s}', 'prompt': mp(RENAME[n], c + ' ' + (BITES if n != '08_lemonpepper' else ''), dp, g),
                 'w': CARD[0], 'h': CARD[1], 'seed': s}
                for n, d, c, dp, g in FLAVOURS if n in RENAME for s in (7, 23)],
    'covers': [{'name': f'cover_{n[3:]}_n_s{s}', 'prompt': mp(RENAME[n], c + ' ' + BITES, dp, g, COVER_EXTRA), 'w': COVER[0],
                'h': COVER[1], 'seed': s} for n, d, c, dp, g in FLAVOURS if n in ('01_southern', '02_korean') for s in (7, 23)],
}
if __name__ == '__main__':
    json.dump(spec, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
    print('masters', len(spec['masters']), 'covers', len(spec['covers']))
