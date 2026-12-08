"""Spec for the mousse post (D20-D22): 10 egg-free mousses in small glasses on the gold-rim plate.

Modes as in spec_pannacotta.py: OUT.json --masters-only | --clean-only --from NAME | --from-image NAME [--only 02,03]
[--seeds 0,1,2]. Garnishes come from the render list (5_imagery 5.5a) where possible; new ones (lemon slice, cherry,
cookie) are marked NEW and get 3 seeds.
"""
import json
import sys
from house_style import CARD, COVER, KEEP_GLASS, glass_edit_prompt, glass_master_prompt

DARK = ('an airy, light dark chocolate mousse in a deep, even cocoa brown with a fine, soft, velvety texture and a '
        'smooth, gently swirled top')
D_TOP = ''
D_GARNISH = ('one small, neat dollop of softly whipped cream in the centre and two small, thin, flat, angular snapped '
             'dark chocolate shards leaning on it.')
# House rule (Albert, 7 Dec 2026): covers show the whole dessert - no spoon, no bite taken.
COVER_EXTRA = 'The dessert is whole and untouched, with no spoon or cutlery anywhere in the frame.'

FLAVOURS = [  # name, mousse look, top layer, garnish
    ('02_whitechoc', 'an airy white chocolate mousse in a soft ivory white, smooth and creamy against the glass like softly whipped cream, with a perfectly even colour',
     'A thin, even layer of glossy ruby-red raspberry coulis covers the top of the mousse.',
     'two fresh raspberries and one tiny mint leaf.'),
    ('03_caramel', 'an airy salted caramel mousse in a soft caramel beige, smooth and creamy against the glass like softly whipped cream, with a perfectly even colour',
     'A thin, even layer of glossy amber caramel sauce covers the top of the mousse.',
     'one thin shard of golden caramel brittle standing at an angle and a few flakes of sea salt.'),
    ('04_cookies', 'an airy cookies and cream mousse, creamy off-white with fine, irregular, crumbly bits of dark chocolate cookie of mixed sizes swirled unevenly through it, its top flat',
     'A light, even sprinkle of fine dark chocolate cookie crumbs covers the top.',  # NEW
     'one small round chocolate sandwich cookie with two plain, smooth, flat dark chocolate wafers and a white cream filling, standing upright, half pushed into the mousse.'),
    ('05_strawberry', 'an airy strawberry mousse in a soft, natural strawberry pink, smooth and creamy against the glass like softly whipped cream, with a perfectly even colour',
     '', 'one fresh strawberry cut in half, cut side facing the camera, and one tiny mint leaf.'),
    ('06_lemon', 'an airy lemon mousse in a soft, pale lemon yellow with a perfectly even colour', '',
     'one small, neat dollop of softly whipped cream and one thin half-moon slice of fresh lemon.'),  # NEW
    ('07_mango', 'an airy mango mousse in a soft pastel mango yellow, paler than the purée on top, smooth and creamy against the glass like softly whipped cream, with a perfectly even colour',
     'A thin, even layer of glossy bright orange mango purée covers the top of the mousse.',
     'three small neat cubes of fresh mango and one tiny mint leaf.'),
    ('08_blueberry', 'an airy blueberry mousse in a soft, natural lilac-purple, smooth and creamy against the glass like softly whipped cream, with a perfectly even colour',
     'A thin layer of glossy dark purple blueberry compote with a few whole berries covers the top.',
     'a few fresh blueberries and one tiny mint leaf.'),
    ('09_pistachio', 'an airy pistachio mousse in a soft, muted, natural pistachio green, smooth and creamy against the glass like softly whipped cream, with a perfectly even colour', '',
     'a small scatter of roughly chopped natural roasted pistachio kernels, about a teaspoon: matte, unglazed, irregular pieces with dull green and pale-yellow centres and thin papery purple-brown skin on some edges.'),
    ('10_cherry', 'an airy cherry mousse in a soft, natural rosy cherry pink, smooth and creamy against the glass like softly whipped cream, with a perfectly even colour',
     'A thin layer of glossy deep red cherry compote covers the top of the mousse.',
     'one fresh dark red cherry with its stem.'),  # NEW
]
CLEAN = ('Change only the mousse and its top: make the mousse a plain, airy, uniform ivory-white with a perfectly even '
         'colour, and remove everything on top so the top surface is bare and smooth. Keep the glass and its fill '
         'level exactly as they are.')

spec = {
    'masters': [{'name': f'01_darkchoc_s{s}', 'prompt': glass_master_prompt(DARK, D_TOP, D_GARNISH), 'w': CARD[0],
                 'h': CARD[1], 'seed': s} for s in (7, 23, 51)],
    'covers': [{'name': f'cover_s{s}', 'prompt': glass_master_prompt(DARK, D_TOP, D_GARNISH, COVER_EXTRA),
                'w': COVER[0], 'h': COVER[1], 'seed': s} for s in (7, 23, 51, 88)],
    'edits': {'from': '01_darkchoc_s7', 'keep': KEEP_GLASS,
              'items': [{'name': n, 'prompt': glass_edit_prompt(d, t, g)} for n, d, t, g in FLAVOURS]},
}

if __name__ == '__main__':
    master = sys.argv[sys.argv.index('--from') + 1] if '--from' in sys.argv else spec['edits']['from']
    only = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None
    seeds = [int(x) for x in sys.argv[sys.argv.index('--seeds') + 1].split(',')] if '--seeds' in sys.argv else [0]
    if '--masters-only' in sys.argv:
        spec = {k: spec[k] for k in ('masters', 'covers')}
    elif '--clean-only' in sys.argv:
        spec = {'edits': {'from': master, 'keep': KEEP_GLASS,
                          'items': [{'name': f'00_clean_s{sd}', 'prompt': CLEAN, 'seed': sd} for sd in (0, 1)]}}
    elif '--from-image' in sys.argv:
        name = sys.argv[sys.argv.index('--from-image') + 1]
        spec = {'edits': {'from': name, 'keep': KEEP_GLASS,
                          'items': [dict(it, name=f"{it['name']}_s{sd}", seed=sd) for it in spec['edits']['items']
                                    if not only or it['name'][:2] in only for sd in seeds]}}
    json.dump(spec, open(sys.argv[1], 'w'), indent=1)
    eds = spec.get('edits', {}).get('items', [])
    print('masters', len(spec.get('masters', [])), 'covers', len(spec.get('covers', [])), 'edits', len(eds))
