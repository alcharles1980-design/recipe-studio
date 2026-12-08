"""Spec for the Thai curry post (D40-D42): 12 curries in the gold-rimmed bowl with a jasmine rice dome. One Z-Image
master per flavour on 3 seeds plus 4 covers (the omelette/biryani route). Usage: python spec_thaicurry.py OUT.json"""
import json
import sys
from house_style import CARD, COVER, curry_master_prompt as mp

COVER_EXTRA = 'The dish is whole and untouched, with no fork, spoon or cutlery anywhere in the frame.'
FLAVOURS = [  # name, curry, what shows in the sauce, garnish on top of the curry
    ('01_greenchicken', 'a Thai green chicken curry in a glossy pale green coconut sauce',
     'Pieces of tender chicken, round green Thai aubergine slices and green beans show in the sauce.',
     'a few fresh Thai basil leaves and two thin slices of red chilli on the curry.'),
    ('02_redbeef', 'a Thai red beef curry in a glossy orange-red coconut sauce',
     'Thin slices of tender beef and strips of red pepper show in the sauce.',
     'a few small fresh coriander leaves on the curry.'),
    ('03_massaman', 'a Thai massaman beef curry in a rich glossy reddish-brown coconut sauce',
     'Chunks of tender beef and golden potato chunks show in the sauce.',
     'a small scatter of roasted peanuts on the curry.'),
    ('04_panang', 'a Thai panang beef curry in a thick glossy deep orange-red coconut sauce',
     'Thin slices of tender beef show in the thick sauce, with a swirl of white coconut cream on top.',
     'a few thin shreds of lime leaf on the curry.'),
    ('05_yellowchicken', 'a Thai yellow chicken curry in a glossy golden-yellow coconut sauce',
     'Pieces of tender chicken, potato chunks and onion petals show in the sauce.',
     'a few crispy fried shallots on the curry.'),
    ('06_redduck', 'a Thai red duck curry in a glossy orange-red coconut sauce',
     'Slices of duck breast with a thin rim of fat, pineapple chunks, cherry tomatoes and red grapes show in the sauce.',
     'two small sprigs of Thai basil on the curry.'),
    ('07_greenprawn', 'a Thai green prawn curry in a glossy pale green coconut sauce',
     'Plump pink king prawns and green beans show in the sauce.',
     'one lime wedge resting on the rim of the curry.'),
    ('08_redprawn', 'a Thai red prawn and pineapple curry in a glossy orange-red coconut sauce',
     'Plump pink king prawns and golden pineapple chunks show in the sauce.',
     'two thin round slices of red chilli and a few coriander leaves on the curry.'),
    ('09_jungle', 'a Thai jungle curry with pork in a thin, clear, reddish broth with no coconut milk',
     'Slices of pork, green beans, baby corn and bamboo shoots show in the broth.',
     'a few fresh green peppercorns on the stem on the curry.'),
    ('10_pumpkin', 'a Thai red pumpkin curry in a glossy orange-red coconut sauce',
     'Chunks of soft orange pumpkin show in the sauce.',
     'a small scatter of toasted pumpkin seeds on the curry.'),
    ('11_greentofu', 'a Thai green tofu and vegetable curry in a glossy pale green coconut sauce',
     'Golden cubes of fried tofu, broccoli florets and baby corn show in the sauce.',
     'a few thin slices of spring onion on the curry.'),
    ('12_khaosoi', 'Thai khao soi: a golden-yellow curry coconut soup with soft egg noodles and a chicken drumstick',
     'A tangle of crispy fried egg noodles sits on top of the soup.',
     'one lime wedge and a few pickled mustard green pieces at the side.'),
]
spec = {
    'masters': [{'name': f'{n}_s{s}', 'prompt': mp(c, sh, g), 'w': CARD[0], 'h': CARD[1], 'seed': s}
                for n, c, sh, g in FLAVOURS for s in (7, 23, 51)],
    'covers': [{'name': f'cover_s{s}', 'prompt': mp(FLAVOURS[0][1], FLAVOURS[0][2], FLAVOURS[0][3], COVER_EXTRA),
                'w': COVER[0], 'h': COVER[1], 'seed': s} for s in (7, 23, 51, 88)],
}

if __name__ == '__main__':
    json.dump(spec, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
    print('masters', len(spec['masters']), 'covers', len(spec['covers']))
