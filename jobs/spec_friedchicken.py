"""Spec for the fried chicken post (D71-D74): pieces piled on the gold-rim plate with a small dip bowl. One Z-Image
master per dish on 3 seeds plus 4 covers. Usage: python spec_friedchicken.py OUT.json"""
import json
import sys
from house_style import CARD, COVER, fried_chicken_master_prompt as mp

COVER_EXTRA = 'Everything is fresh and untouched, with no fork, knife or cutlery anywhere in the frame.'
FLAVOURS = [  # name, dish, chicken, dip, garnish
    ('01_southern', 'Southern fried chicken', 'Chunky boneless thigh pieces with a craggy, deep golden-brown buttermilk crust.',
     'smooth, glossy golden honey mustard dip.', 'On the chicken: two small fresh thyme sprigs.'),
    ('02_korean', 'Korean fried chicken', 'Boneless thigh pieces coated in a shiny sticky deep red gochujang glaze.',
     'creamy pale orange gochujang mayonnaise.', 'On the chicken: a sprinkle of white sesame seeds and thinly sliced green spring onion.'),
    ('03_nashville', 'Nashville hot chicken', 'Crisp boneless thigh pieces brushed with glossy brick-red cayenne chilli oil.',
     'thick white ranch dip flecked with green herbs.', 'On the chicken: a few round slices of dill pickle.'),
    ('04_buffalo', 'Buffalo chicken wings', 'Crisp chicken wings coated in glossy bright orange buffalo hot sauce.',
     'chunky white blue cheese dip with crumbles of blue cheese.', 'Beside the wings: three short sticks of pale green celery.'),
    ('05_karaage', 'Japanese karaage chicken', 'Bite-sized boneless thigh pieces with a light, crisp, golden potato-starch crust.',
     'pale yellow lemon mayonnaise.', 'Beside the chicken: one wedge of fresh lemon.'),
    ('06_cajun', 'Cajun popcorn chicken', 'Small crunchy bite-sized chicken pieces with a reddish-golden spiced crust.',
     'pale pink remoulade sauce with tiny capers and herbs.', 'On the chicken: a sprinkle of chopped green parsley.'),
    ('07_garlicherb', 'garlic and herb fried chicken', 'Boneless thigh pieces with a crisp golden crust flecked with green herbs.',
     'smooth thick white garlic aioli.', 'On the chicken: a sprinkle of finely snipped green chives.'),
    ('08_lemonpepper', 'lemon pepper chicken tenders', 'Long golden crisp chicken strips speckled with cracked black pepper.',
     'thick white garlic yogurt dip with chopped green herbs.', 'On the chicken: a few thin curls of bright yellow lemon zest.'),
    ('09_parmesan', 'parmesan crusted fried chicken', 'Boneless thigh pieces with a crisp, pale golden parmesan and breadcrumb crust.',
     'rich red marinara tomato sauce.', 'On the chicken: a light dusting of finely grated parmesan and one small fresh basil leaf.'),
    ('10_coconut', 'coconut fried chicken', 'Boneless thigh pieces with a crunchy golden crust of shredded coconut.',
     'glossy translucent red sweet chilli sauce with chilli flecks.', 'On the chicken: a few small fresh coriander leaves.'),
    ('11_peri', 'peri-peri fried chicken', 'Crisp boneless thigh pieces with a red-orange peri-peri spice crust.',
     'pale green-white lime crema.', 'Beside the chicken: one wedge of fresh lime.'),
]
spec = {
    'masters': [{'name': f'{n}_s{s}', 'prompt': mp(d, c, dp, g), 'w': CARD[0], 'h': CARD[1], 'seed': s}
                for n, d, c, dp, g in FLAVOURS for s in (7, 23, 51)],
    'covers': [{'name': f'cover_{n[3:]}_s{s}', 'prompt': mp(d, c, dp, g, COVER_EXTRA), 'w': COVER[0], 'h': COVER[1], 'seed': s}
               for n, d, c, dp, g in FLAVOURS if n in ('01_southern', '02_korean') for s in (7, 23)],
}
if __name__ == '__main__':
    json.dump(spec, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
    print('masters', len(spec['masters']), 'covers', len(spec['covers']))
