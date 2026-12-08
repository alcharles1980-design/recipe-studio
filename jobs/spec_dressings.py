"""Spec for the salad dressing post (D48-D51): a small salad on the gold-rim plate, drizzled, with a little glass jug of the
dressing beside it. One Z-Image master per dressing on 3 seeds plus 4 covers. Usage: python spec_dressings.py OUT.json"""
import json
import sys
from house_style import CARD, COVER, dressing_master_prompt as mp

COVER_EXTRA = 'Everything is fresh and untouched, with no fork, spoon or cutlery anywhere in the frame.'
FLAVOURS = [  # name, the dressing as it looks, the salad on the plate
    ('01_french', 'a classic French vinaigrette, glossy pale gold with tiny flecks of shallot',
     'soft round butterhead lettuce leaves with a few snipped chives on top.'),
    ('02_balsamic', 'a balsamic vinaigrette, glossy dark brown',
     'peppery rocket leaves with a few halved red cherry tomatoes.'),
    ('03_honeymustard', 'a honey mustard dressing, creamy golden yellow with a few whole mustard seeds',
     'crisp little gem lettuce leaves with a few thin slices of green apple.'),
    ('04_caesar', 'a Caesar dressing, thick, creamy and pale ivory',
     'crisp torn romaine lettuce with a few golden croutons and thin shavings of parmesan.'),
    ('05_ranch', 'a ranch dressing, thick creamy white with fine green flecks of chives and dill',
     'a crunchy chopped salad of romaine lettuce, cucumber half-moons and halved cherry tomatoes.'),
    ('06_bluecheese', 'a blue cheese dressing, thick creamy white with small crumbs of blue cheese',
     'one neat wedge of crisp iceberg lettuce with a few crumbs of blue cheese and snipped chives on top.'),
    ('07_thousand', 'a Thousand Island dressing, creamy pale pink-orange with tiny green flecks of gherkin',
     'finely shredded iceberg lettuce with a few wedges of red tomato.'),
    ('08_greengoddess', 'a green goddess dressing, creamy pale green flecked with fresh herbs',
     'little gem lettuce leaves with thin slices of cucumber and radish.'),
    ('09_lemonherb', 'a lemon herb vinaigrette, glossy pale yellow with fine green flecks of parsley',
     'peppery rocket with very thin slices of fresh fennel and one thin lemon slice.'),
    ('10_tahini', 'a tahini lemon dressing, smooth, creamy and pale beige',
     'shredded curly kale with a few chickpeas and bright red pomegranate seeds.'),
    ('11_sesameginger', 'a sesame ginger dressing, glossy amber-brown with a few sesame seeds',
     'finely shredded purple cabbage and carrot ribbons with a sprinkle of white sesame seeds.'),
    ('12_miso', 'a miso dressing, creamy pale caramel colour',
     'baby spinach leaves with thin cucumber slices and a few bright green shelled edamame beans.'),
    ('13_raspberry', 'a raspberry vinaigrette, glossy bright pink-red',
     'baby spinach leaves with a few fresh whole raspberries and small crumbles of white goat\'s cheese.'),
    ('14_greek', 'a Greek red wine vinaigrette, glossy golden with flecks of dried oregano',
     'chunks of red tomato and cucumber with a slab of white feta cheese and a few black olives.'),
    ('15_avocadolime', 'an avocado lime dressing, thick, smooth and bright pale green',
     'crisp romaine lettuce with golden sweetcorn kernels and halved cherry tomatoes.'),
]
spec = {
    'masters': [{'name': f'{n}_s{s}', 'prompt': mp(d, sl), 'w': CARD[0], 'h': CARD[1], 'seed': s}
                for n, d, sl in FLAVOURS for s in (7, 23, 51)],
    'covers': [{'name': f'cover_s{s}', 'prompt': mp(FLAVOURS[0][1], FLAVOURS[0][2], COVER_EXTRA),
                'w': COVER[0], 'h': COVER[1], 'seed': s} for s in (7, 23, 51, 88)],
}

if __name__ == '__main__':
    json.dump(spec, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
    print('masters', len(spec['masters']), 'covers', len(spec['covers']))
