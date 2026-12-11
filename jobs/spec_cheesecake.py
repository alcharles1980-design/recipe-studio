"""Spec for the cheesecake post (D77-D79): cards show one slice on the gold-rim plate; covers show the whole uncut cake.
Usage: python spec_cheesecake.py OUT.json"""
import json
import sys
from house_style import CARD, COVER, cheesecake_master_prompt as mp

COVER_EXTRA = 'Everything is fresh and untouched, with no spoon, fork, knife or cutlery anywhere in the frame.'
FLAVOURS = [  # name, dish, look, garnish
    ('01_newyork', 'a New York baked cheesecake', 'A dense, creamy pale ivory filling with a smooth golden top and a thin golden digestive biscuit base.',
     'On top: a small pool of glossy bright red strawberry sauce running down the back of the slice.'),
    ('02_basque', 'a Basque burnt cheesecake', 'No base; a deeply caramelised dark brown, almost black top and edges with rippled parchment folds, and a soft creamy pale centre.',
     'On top: nothing; the burnt top is the finish.'),
    ('03_japanese', 'a Japanese souffle cheesecake', 'A tall, light, fluffy pale golden sponge-like slice with a smooth light brown top and no base.',
     'On top: a light even dusting of icing sugar.'),
    ('04_ricotta', 'an Italian ricotta cheesecake', 'A slightly grainy pale cream filling with a golden brown top and a thin golden biscuit base.',
     'On top: a few thin curls of bright orange zest.'),
    ('05_berry', 'a no-bake vanilla cheesecake', 'A smooth, bright white creamy filling on a thick golden digestive biscuit base.',
     'On top: a small cluster of fresh raspberries and blueberries.'),
    ('06_chocolate', 'a baked chocolate cheesecake', 'A smooth, dense dark chocolate filling on a dark chocolate biscuit base.',
     'On top: a small pile of dark chocolate shavings.'),
    ('07_speculoos', 'a no-bake speculoos biscuit cheesecake', 'A smooth light caramel-coloured filling on a golden-brown spiced biscuit base, under a thin glossy layer of smooth caramel-brown biscuit spread.',
     'On top: one whole golden-brown spiced biscuit standing in the topping.'),
    ('08_caramel', 'a salted caramel baked cheesecake', 'A creamy pale ivory filling on a golden biscuit base, topped with a glossy amber caramel layer that drips down the cut side.',
     'On top: a few visible white flakes of sea salt.'),
    ('09_lemon', 'a lemon swirl baked cheesecake', 'A pale creamy filling swirled with bright yellow ripples of lemon curd, on a golden biscuit base.',
     'On top: a small glossy swirl of bright yellow lemon curd.'),
]
spec = {
    'masters': [{'name': f'{n}_s{s}', 'prompt': mp(d, lk, g), 'w': CARD[0], 'h': CARD[1], 'seed': s}
                for n, d, lk, g in FLAVOURS for s in (7, 23, 51)],
    'covers': [{'name': f'cover_{n[3:]}_s{s}', 'prompt': mp(d, lk, g, COVER_EXTRA, whole=True), 'w': COVER[0], 'h': COVER[1], 'seed': s}
               for n, d, lk, g in FLAVOURS if n in ('01_newyork', '08_caramel') for s in (7, 23)],
}
if __name__ == '__main__':
    json.dump(spec, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
    print('masters', len(spec['masters']), 'covers', len(spec['covers']))
