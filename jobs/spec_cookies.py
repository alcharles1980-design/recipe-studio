"""Spec for the cookie post (D44-D46): 15 cookies as a stack of three on the gold-rim plate. One Z-Image master per
cookie on 3 seeds plus 4 covers (the omelette / biryani / Thai curry route). Usage: python spec_cookies.py OUT.json"""
import json
import sys
from house_style import CARD, COVER, cookie_master_prompt as mp

COVER_EXTRA = ('The cookies are whole and untouched, each a complete round with a smooth unbroken edge, and no fork, spoon or '
               'cutlery anywhere in the frame.')
FLAVOURS = [  # name, cookie, what shows in the dough, garnish
    ('01_chocchip', 'chewy golden chocolate chip cookies', 'Melting chunks of dark chocolate show across the golden tops.',
     'three small chunks of dark chocolate on the plate beside the stack and a few flakes of sea salt on the top cookie.'),
    ('02_doublechoc', 'chewy dark brown double chocolate cookies made with cocoa',
     'Glossy chunks of dark chocolate show across the deep brown crackled tops.',
     'two thin snapped shards of dark chocolate leaning against the stack.'),
    ('03_whitechocrasp', 'chewy golden white chocolate and raspberry cookies',
     'Creamy white chocolate chunks and small crimson pieces of raspberry show across the golden tops.',
     'two fresh whole raspberries on the plate beside the stack.'),
    ('04_oatraisin', 'chewy golden oatmeal raisin cookies with a nubbly rolled-oat texture',
     'Plump dark raisins and flakes of rolled oats show across the golden tops.',
     'a small neat pile of about eight plump raisins on the plate beside the stack.'),
    ('05_peanutbutter', 'chewy golden peanut butter cookies with a criss-cross fork pattern pressed into each top',
     'The tops are golden with a neat criss-cross pattern of fork lines.',
     'a few halved roasted peanuts on the plate beside the stack.'),
    ('06_snickerdoodle', 'soft pale golden snickerdoodle cookies rolled in cinnamon sugar',
     'The crackled tops are evenly coated in a fine sparkle of cinnamon sugar.',
     'one cinnamon stick lying on the plate beside the stack.'),
    ('07_saltedcaramel', 'chewy golden salted caramel cookies',
     'Soft golden pools of melted caramel fudge pieces show across the tops.',
     'a few large flakes of sea salt on the top cookie and one thin golden caramel shard leaning against the stack.'),
    ('08_lemoncrinkle', 'soft pale yellow lemon crinkle cookies rolled in icing sugar',
     'Deep cracks run across the snowy white icing-sugar tops, showing the pale yellow cookie inside.',
     'one thin round slice of lemon on the plate beside the stack.'),
    ('09_redvelvet', 'soft deep red velvet cookies', 'Creamy white chocolate chunks show across the deep red crackled tops.',
     'three white chocolate buttons on the plate beside the stack.'),
    ('10_ginger', 'chewy dark golden-brown ginger molasses cookies rolled in sugar',
     'Deep cracks run across the sparkling sugar-coated tops.',
     'three small cubes of crystallised ginger on the plate beside the stack.'),
    ('11_matcha', 'chewy pale green matcha cookies', 'Creamy white chocolate chunks show across the soft green tops.',
     'a light dusting of bright green matcha powder on the plate beside the stack.'),
    ('12_cranpecan', 'chewy golden cranberry pecan cookies',
     'Ruby-red dried cranberries and pieces of pecan show across the golden tops.',
     'two whole pecan halves on the plate beside the stack.'),
    ('13_smores', "chewy golden s'mores cookies", 'Toasted golden mini marshmallows and melting chocolate chunks show across the tops.',
     'one large toasted marshmallow on the plate beside the stack.'),
    ('14_hazelnut', 'chewy dark brown chocolate hazelnut cookies',
     'Glossy swirls of chocolate hazelnut spread and pieces of roasted hazelnut show across the tops.',
     'three whole roasted hazelnuts on the plate beside the stack.'),
    ('15_speculoos', 'chewy golden brown spiced speculoos biscuit cookies',
     'Ribbons of caramel-brown biscuit spread and crumbs of crisp spiced biscuit show across the tops.',
     'one small rectangular crisp spiced caramel biscuit leaning against the stack.'),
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
