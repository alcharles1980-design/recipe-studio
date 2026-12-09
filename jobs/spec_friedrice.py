"""Spec for the fried rice post (D59-D61): a smooth dome turned out from a bowl onto the gold-rim plate. One Z-Image master
per dish on 3 seeds plus 4 covers. Usage: python spec_friedrice.py OUT.json"""
import json
import sys
from house_style import CARD, COVER, fried_rice_master_prompt as mp

COVER_EXTRA = 'Everything is fresh and untouched, with no spoon, chopsticks or cutlery anywhere in the frame.'
FLAVOURS = [  # name, dish, what shows in the rice, garnish on top
    ('01_egg', 'a classic egg fried rice', 'The rice is pale golden, with soft ribbons of scrambled egg and a few green peas.',
     'On top: a small neat pile of thinly sliced green spring onion.'),
    ('02_chicken', 'a chicken fried rice', 'The rice is light golden brown from soy sauce, with small cubes of golden cooked chicken, peas and diced carrot.',
     'On top: a light sprinkle of toasted sesame seeds.'),
    ('03_special', 'a Chinese special fried rice', 'The rice is golden, with diced red-edged char siu roast pork, scrambled egg, peas and beansprouts.',
     'On top: three curled pink cooked king prawns with their tails on.'),
    ('04_yangzhou', 'a Yangzhou fried rice', 'The rice is pale and glossy, with small cubes of pink ham, yellow scrambled egg, green peas and sweetcorn.',
     'On top: a few short lengths of snipped green chives.'),
    ('05_pineapple', 'a Thai pineapple fried rice', 'The rice is bright yellow from curry powder, with juicy chunks of golden pineapple and red pepper.',
     'On top: a few golden toasted cashew nuts and two small coriander sprigs.'),
    ('06_basil', 'a Thai basil chicken fried rice', 'The rice is deep golden brown, with minced chicken, slices of green bean and red chilli.',
     'On top: a small cluster of crispy fried dark green Thai basil leaves and a few thin slices of red chilli.'),
    ('07_nasigoreng', 'an Indonesian nasi goreng', 'The rice is a glossy dark caramel brown from sweet soy sauce, with small pieces of chicken.',
     'On top: one fried egg with a crisp lacy white edge and a firm set yolk, and a little scatter of crispy fried shallots.'),
    ('08_kimchi', 'a Korean kimchi fried rice', 'The rice is a vivid orange-red from kimchi and gochujang, with chopped kimchi showing.',
     'On top: a small pile of thin strips of dark green toasted seaweed.'),
    ('09_garlic', 'a Japanese garlic fried rice', 'The rice is pale golden and buttery, with flecks of golden garlic.',
     'On top: a small pile of thin crisp golden-brown fried garlic chips.'),
    ('10_sichuan', 'a spicy Sichuan pork fried rice', 'The rice is reddish brown from chilli oil, with browned minced pork and chopped green spring onion.',
     'On top: three small whole dried red chillies and a pinch of crushed Sichuan peppercorns.'),
    ('11_tofu', 'a vegetable and tofu fried rice', 'The rice is golden, with crisp golden cubes of tofu, peas, diced carrot and red pepper.',
     'On top: a small tuft of fresh green pea shoots.'),
]
spec = {
    'masters': [{'name': f'{n}_s{s}', 'prompt': mp(d, sh, g), 'w': CARD[0], 'h': CARD[1], 'seed': s}
                for n, d, sh, g in FLAVOURS for s in (7, 23, 51)],
    'covers': [{'name': f'cover_{n[3:]}_s{s}', 'prompt': mp(d, sh, g, COVER_EXTRA), 'w': COVER[0], 'h': COVER[1], 'seed': s}
               for n, d, sh, g in FLAVOURS if n in ('03_special', '07_nasigoreng') for s in (7, 23)],
}

if __name__ == '__main__':
    json.dump(spec, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
    print('masters', len(spec['masters']), 'covers', len(spec['covers']))
