"""Retake for the fried rice post: nasi goreng with the fried egg's yolk cooked firm (the card says whites and yolks firm;
friedrice_v1 drew a glossy runny-looking yolk). Usage: python spec_friedrice_retake.py OUT.json"""
import json
import sys
from house_style import CARD, COVER, fried_rice_master_prompt as mp
from spec_friedrice import COVER_EXTRA, FLAVOURS

n, d, sh, _ = next(f for f in FLAVOURS if f[0] == '07_nasigoreng')
G = ('On top: one fried egg with a crisp lacy white edge and a fully cooked yolk, firm, pale yellow and matte like a '
     'hard-cooked yolk, and a little scatter of crispy fried shallots.')
spec = {
    'masters': [{'name': f'{n}_firm_s{s}', 'prompt': mp(d, sh, G), 'w': CARD[0], 'h': CARD[1], 'seed': s} for s in (7, 23, 51, 88)],
    'covers': [{'name': f'cover_nasigoreng_firm_s{s}', 'prompt': mp(d, sh, G, COVER_EXTRA), 'w': COVER[0], 'h': COVER[1], 'seed': s}
               for s in (7, 23)],
}
if __name__ == '__main__':
    json.dump(spec, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
    print('masters', len(spec['masters']), 'covers', len(spec['covers']))
