"""Spec for the spaghetti post (D23-D26): 10 sauces, spaghetti in a shallow pasta bowl with a gold edge.

Modes as in spec_mousse.py: OUT.json --masters-only | --clean-only --from NAME | --from-image NAME [--only 02,03]
[--seeds 1,2,3] (seed 0 is avoided, E131). Every garnish here is new to the render list: 3 seeds each.
"""
import json
import sys
from house_style import CARD, COVER, KEEP_BOWL, pasta_edit_prompt, pasta_master_prompt

MARINARA = ('spaghetti marinara: al dente spaghetti tossed in a glossy, bright red tomato sauce with small soft pieces '
            'of tomato, a little sauce pooled at the base of the nest')
M_GARNISH = 'three small fresh green basil leaves, torn, resting on top of the nest.'
# House rule (Albert, 7 Dec 2026): covers show the whole dish - no fork, spoon or bite taken.
COVER_EXTRA = 'The dish is whole and untouched, with no fork, spoon or cutlery anywhere in the frame.'

# Round-1 review retakes (spaghetti_v5) for 02, 07, 08, 09 use the wording in ROUND1 below.
FLAVOURS = [  # name, the spaghetti and its sauce, garnish
    ('02_bolognese', 'spaghetti bolognese: spaghetti tossed in a thick, glossy, saucy brown-red ragù of finely minced beef '
     'simmered in tomato, soft and spoonable, with a generous spoonful of ragù on top of the nest',
     'a few thin, curled shavings of parmesan cheese.'),
    ('03_arrabbiata', 'spaghetti arrabbiata: spaghetti tossed in a deep red, glossy tomato sauce flecked with small red '
     'chilli flakes', 'four thin round slices of fresh red chilli.'),
    ('04_puttanesca', 'spaghetti puttanesca: spaghetti tossed in a rich red tomato sauce with pieces of black olive and '
     'small green capers through it', 'three whole pitted black olives and a few small capers.'),
    ('05_carbonara', 'spaghetti carbonara: spaghetti coated in a silky, creamy, glossy pale golden sauce of egg yolk and '
     'pecorino that clings to every strand',
     'a small pile of crisp, golden-brown fried guanciale pieces with browned edges and a light sprinkle of coarsely '
     'cracked black pepper.'),
    ('06_alfredo', 'spaghetti alfredo: spaghetti coated in a smooth, glossy, creamy ivory-white parmesan cream sauce',
     'a small pinch of finely chopped fresh flat-leaf parsley.'),
    ('07_cacio', 'spaghetti cacio e pepe: spaghetti coated in a creamy, glossy, pale ivory pecorino cheese sauce with a fine, '
     'even scattering of freshly cracked black pepper',
     'a small, soft mound of finely grated pecorino with a light pinch of coarsely cracked black pepper on it.'),
    ('08_pesto', 'spaghetti with basil pesto: spaghetti coated in a vibrant, fresh green basil pesto',
     'a small scatter of toasted golden pine nuts and one small fresh basil leaf.'),
    ('09_aglio', 'spaghetti aglio e olio: spaghetti glossy with golden olive oil, with thin golden slices of garlic and a '
     'few red chilli flakes through it', 'a small scatter of crisp golden garlic slices and a pinch of red chilli flakes.'),
    ('10_mushroom', 'creamy mushroom spaghetti: spaghetti coated in a pale beige cream sauce with golden sliced chestnut '
     'mushrooms through it',
     'a few golden sautéed mushroom slices and two small sprigs of fresh thyme with tiny, round, soft green leaves.'),
]
ROUND1 = {
 "02_bolognese": [
  "spaghetti bolognese: spaghetti tossed in a thick, saucy, deep red-brown ragù in which the minced beef is fine, irregular and crumbly, broken into tiny shreds that melt into the tomato sauce, with a generous spoonful of ragù on top of the nest",
  "three thin, flat shavings of parmesan cheese lying on the ragù."
 ],
 "07_cacio": [
  "spaghetti cacio e pepe: spaghetti glistening in a smooth, glossy, creamy, pale ivory cheese sauce that coats every strand, with freshly cracked black pepper in small, irregular, angular flakes of different sizes",
  "a light, fluffy snow of finely grated pecorino and a pinch of coarsely cracked black pepper flakes."
 ],
 "08_pesto": [
  "spaghetti with basil pesto: spaghetti coated in a vibrant, fresh green basil pesto",
  "a small scatter of toasted pine nuts, small, slender and teardrop-shaped, lightly golden-brown on their edges, and one small fresh basil sprig."
 ],
 "09_aglio": [
  "spaghetti aglio e olio: spaghetti glossy with golden olive oil, with thin golden slices of garlic and a few red chilli flakes through it",
  "a small scatter of thin, crisp, golden-brown fried garlic chips with darker golden edges and a pinch of red chilli flakes."
 ]
}
ROUND1B = {
 "02_bolognese": [
  "spaghetti bolognese: spaghetti tossed in a thick, glossy, slow-cooked meat ragù that looks like a smooth, deep red-brown tomato sauce with the meat broken down finely into it, coating the strands, with a spoonful of the same smooth ragù on top of the nest",
  "three thin, flat shavings of parmesan cheese lying on the ragù."
 ],
 "07_cacio": [
  "spaghetti cacio e pepe: spaghetti coated in a smooth, creamy, glossy pale ivory cheese sauce, lightly flecked with finely ground grey-black pepper like a soft dusting",
  "a light, fluffy snow of finely grated pecorino."
 ]
}  # spaghetti_v6
CLEAN = ('Change only the spaghetti and its garnish: make it plain cooked spaghetti, pale golden and lightly glossy with a '
         'little olive oil, with no sauce and nothing on top. Keep the bowl and the shape and size of the twirled nest '
         'exactly as they are.')

spec = {
    'masters': [{'name': f'01_marinara_s{s}', 'prompt': pasta_master_prompt(MARINARA, M_GARNISH), 'w': CARD[0],
                 'h': CARD[1], 'seed': s} for s in (7, 23, 51)],
    'covers': [{'name': f'cover_s{s}', 'prompt': pasta_master_prompt(MARINARA, M_GARNISH, COVER_EXTRA),
                'w': COVER[0], 'h': COVER[1], 'seed': s} for s in (7, 23, 51, 88)],
    'edits': {'from': '01_marinara_s7', 'keep': KEEP_BOWL,
              'items': [{'name': n, 'prompt': pasta_edit_prompt(d, g)} for n, d, g in FLAVOURS]},
}

if __name__ == '__main__':
    master = sys.argv[sys.argv.index('--from') + 1] if '--from' in sys.argv else spec['edits']['from']
    only = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None
    seeds = [int(x) for x in sys.argv[sys.argv.index('--seeds') + 1].split(',')] if '--seeds' in sys.argv else [0]
    if '--masters-only' in sys.argv:
        spec = {k: spec[k] for k in ('masters', 'covers')}
    elif '--clean-only' in sys.argv:
        spec = {'edits': {'from': master, 'keep': KEEP_BOWL,
                          'items': [{'name': f'00_clean_s{sd}', 'prompt': CLEAN, 'seed': sd} for sd in (0, 1)]}}
    elif '--from-image' in sys.argv:
        name = sys.argv[sys.argv.index('--from-image') + 1]
        spec = {'edits': {'from': name, 'keep': KEEP_BOWL,
                          'items': [dict(it, name=f"{it['name']}_s{sd}", seed=sd) for it in spec['edits']['items']
                                    if not only or it['name'][:2] in only for sd in seeds]}}
    json.dump(spec, open(sys.argv[1], 'w'), indent=1)
    eds = spec.get('edits', {}).get('items', [])
    print('masters', len(spec.get('masters', [])), 'covers', len(spec.get('covers', [])), 'edits', len(eds))
