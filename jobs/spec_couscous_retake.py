"""Retake for the couscous post (r1#2, r1#3): card 06 with diced lamb (D70; two runs would not draw mince) and slim ivory
pine nuts (the first run's looked like peanuts). retake1 = the mince attempt; retake2 = diced, original grain wording. Usage: python spec_couscous_retake.py OUT.json"""
import json
import sys
from house_style import CARD, couscous_master_prompt as mp

D, SH = 'a spiced lamb and apricot couscous', ('The couscous has small browned cubes of pan-fried spiced lamb, about '
                                               '1.5 cm, and small pieces of orange dried apricot mixed through.')
G = 'On top: a light sprinkle of slim, pale ivory, teardrop-shaped toasted pine nuts.'
spec = {'masters': [{'name': f'06_lamb_r2_s{s}', 'prompt': mp(D, SH, G), 'w': CARD[0], 'h': CARD[1], 'seed': s}
                    for s in (7, 23, 51, 88)], 'covers': []}
if __name__ == '__main__':
    json.dump(spec, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
    print('masters', len(spec['masters']))
