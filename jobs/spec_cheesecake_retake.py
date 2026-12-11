"""Retake for cards 02, 03, 07 (cheesecake v1 review at 2x): Basque and Japanese drew a biscuit base the recipes do not
have; the speculoos biscuit drew as a docked cracker. Usage: python spec_cheesecake_retake.py OUT.json"""
import json
import sys
from house_style import CARD, cheesecake_master_prompt as mp

FLAVOURS = [
    ('02_basque', 'a crustless Basque burnt cheesecake',
     'The creamy pale filling sits directly on the plate, with a deeply caramelised dark brown, almost black top and a '
     'browned bottom edge like the top; soft creamy centre.', 'On top: nothing; the burnt top is the finish.'),
    ('03_japanese', 'a crustless Japanese cotton cheesecake',
     'A very tall, airy, pale golden sponge with tiny air holes and a springy texture, a smooth golden brown top and a '
     'browned bottom edge; the sponge sits directly on the plate.', 'On top: a light even dusting of icing sugar.'),
    ('07_speculoos', 'a no-bake speculoos biscuit cheesecake',
     'A smooth light caramel-coloured filling on a golden-brown spiced crumb base, under a thin glossy layer of smooth '
     'caramel-brown biscuit spread.',
     'On top: one whole rectangular caramel-brown speculoos biscuit with an embossed pattern on its face and smooth crisp '
     'edges, standing in the topping.'),
]
spec = {'masters': [{'name': f'{n}_r{s}', 'prompt': mp(d, lk, g), 'w': CARD[0], 'h': CARD[1], 'seed': s}
                    for n, d, lk, g in FLAVOURS for s in (3, 11, 29, 41)], 'covers': []}
if __name__ == '__main__':
    json.dump(spec, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
    print('masters', len(spec['masters']))
