"""Spec for the omelette post (D27-D30): 12 folded omelettes on the gold-rim plate, eggs just set.

Modes as in spec_spaghetti.py: OUT.json --masters-only | --clean-only --from NAME | --from-image NAME [--only 02,03]
[--seeds 1,2,3] (seed 0 is avoided, E131). Every garnish here is new to the render list: 3 seeds each.
"""
import json
import sys
from house_style import CARD, COVER, KEEP_OMELETTE, omelette_edit_prompt, omelette_master_prompt

HERB = 'a classic French herb omelette, flecked all through with fine chopped green herbs'
H_FILL = ''
H_GARNISH = 'a small pinch of finely chopped fresh chives on top.'
# House rule (Albert, 7 Dec 2026): covers show the whole dish - no fork, knife or bite taken.
COVER_EXTRA = 'The omelette is whole and untouched, with no fork, knife or cutlery anywhere in the frame.'

FLAVOURS = [  # name, the omelette, what shows at the open edge, garnish
    ('02_cheddar', 'a cheddar cheese omelette, plain pale lemon-yellow',
     'A little melted golden cheddar shows at the open end of the omelette.',
     'a small, light pile of finely grated golden-yellow cheddar cheese.'),
    ('03_hamcheese', 'a ham and cheese omelette, plain pale lemon-yellow',
     'Small pieces of pink cooked ham and a little melted cheese show from the open end of the omelette.',
     'one small sprig of fresh flat-leaf parsley.'),
    ('04_mushroom', 'a mushroom and Gruyère omelette, plain pale lemon-yellow',
     'Golden sautéed sliced mushrooms and melted Gruyère cheese show from the open end of the omelette.',
     'exactly three golden sautéed mushroom slices in a small neat row and one small sprig of fresh thyme with tiny, round, soft green leaves.'),
    ('05_spinach', 'a spinach and feta omelette, plain pale lemon-yellow',
     'Dark green wilted spinach and small white crumbs of feta cheese show from the open end of the omelette.',
     'a small scatter of crumbled white feta cheese.'),
    ('06_salmon', 'a smoked salmon and dill omelette, plain pale lemon-yellow',
     'Soft pink ribbons of smoked salmon and a little white cream cheese show from the open end of the omelette.',
     'one loose curl of pink smoked salmon and one small feathery sprig of fresh dill.'),
    ('07_caprese', 'a tomato, mozzarella and basil omelette, plain pale lemon-yellow',
     'Halved red cherry tomatoes, soft melted white mozzarella and a few torn bright green basil leaves show from the open end of the omelette.',
     'one halved red cherry tomato and one small fresh basil leaf.'),
    ('08_masala', 'an Indian masala omelette, pale lemon-yellow, flecked all through with finely chopped red onion, '
     'tomato, green chilli and green coriander', '',
     'a few fresh coriander leaves and three thin round slices of green chilli.'),
    ('09_chorizo', 'a chorizo and red pepper omelette, plain pale lemon-yellow',
     'Round slices of red-orange chorizo and soft strips of red pepper show from the open end of the omelette.',
     'two thin, round, crisp slices of chorizo.'),
    ('10_asparagus', "an asparagus and goat's cheese omelette, plain pale lemon-yellow",
     "Bright green asparagus tips and soft white goat's cheese show from the open end of the omelette.",
     "two short asparagus tips, each about the length of a thumb, lying side by side, and a few small crumbs of white goat's cheese."),
    ('11_denver', 'a Denver omelette, plain pale lemon-yellow',
     'Small diced pink ham, green pepper, spring onion and melted cheddar show from the open end of the omelette.',
     'a small pinch of thinly sliced green spring onion.'),
    ('12_bacon', 'a bacon and cheddar omelette, plain pale lemon-yellow',
     'Crisp pieces of bacon and melted golden cheddar show from the open end of the omelette.',
     'a small scatter of crisp crumbled bacon.'),
]
# v1 clean ("smooth, satiny ... bare, smooth top") came out like plastic (8 Dec 2026): name the egg texture to keep.
CLEAN = ("Change only the omelette's colour flecks and its garnish: remove every green herb fleck and the chopped "
         "chives so the omelette is plain, an even pale lemon-yellow all over. Keep its real cooked-egg texture exactly "
         "as it is: the soft ripples, small creases and folds, the buttery sheen and the open end, and the plate.")
CLEAN_B = ("Remove the chopped chives on top and every green herb fleck in the omelette, leaving a plain omelette in an "
           "even pale lemon-yellow. Keep everything else exactly as it is: the soft rippled texture of cooked egg, the "
           "small creases, the buttery sheen, the open end and the plate.")

spec = {
    'masters': [{'name': f'01_herb_s{s}', 'prompt': omelette_master_prompt(HERB, H_FILL, H_GARNISH), 'w': CARD[0],
                 'h': CARD[1], 'seed': s} for s in (7, 23, 51)],
    'covers': [{'name': f'cover_s{s}', 'prompt': omelette_master_prompt(HERB, H_FILL, H_GARNISH, COVER_EXTRA),
                'w': COVER[0], 'h': COVER[1], 'seed': s} for s in (7, 23, 51, 88)],
    'edits': {'from': '01_herb_s7', 'keep': KEEP_OMELETTE,
              'items': [{'name': n, 'prompt': omelette_edit_prompt(o, f, g)} for n, o, f, g in FLAVOURS]},
}

if __name__ == '__main__':
    master = sys.argv[sys.argv.index('--from') + 1] if '--from' in sys.argv else spec['edits']['from']
    only = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None
    seeds = [int(x) for x in sys.argv[sys.argv.index('--seeds') + 1].split(',')] if '--seeds' in sys.argv else [1, 2, 3]   # seed 0 avoided (E131)
    if '--masters-only' in sys.argv:
        spec = {k: spec[k] for k in ('masters', 'covers')}
    elif '--clean-only' in sys.argv:
        spec = {'edits': {'from': master, 'keep': KEEP_OMELETTE,
                          'items': [{'name': f'00_clean_s{sd}', 'prompt': CLEAN, 'seed': sd} for sd in (1, 2, 3)]
                          + [{'name': f'00_cleanb_s{sd}', 'prompt': CLEAN_B, 'seed': sd} for sd in (1, 2)]}}
    elif '--from-image' in sys.argv:
        name = sys.argv[sys.argv.index('--from-image') + 1]
        spec = {'edits': {'from': name, 'keep': KEEP_OMELETTE,
                          'items': [dict(it, name=f"{it['name']}_s{sd}", seed=sd) for it in spec['edits']['items']
                                    if not only or it['name'][:2] in only for sd in seeds]}}
    json.dump(spec, open(sys.argv[1], 'w'), indent=1)
    eds = spec.get('edits', {}).get('items', [])
    print('masters', len(spec.get('masters', [])), 'covers', len(spec.get('covers', [])), 'edits', len(eds))
