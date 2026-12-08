"""Writes content/cookies.json (D44-D47): 15 chewy drop cookies from one base dough (card 01), makes 16 each.
Shared steps are written once so the same action has the same words on every card. Garnish lines and tips follow the
approved photos (assets/cookies/SOURCES.md). US measures: tools/us_measures.py fill."""
import json
from pathlib import Path

OVEN = 'Heat the oven to 180 °C (160 °C fan, 350 °F); line 2 large trays with baking paper.'
BEAT = lambda extra='the egg and vanilla': f'Beat the butter and sugar 2 minutes, until pale and fluffy; beat in {extra}.'
DRY = 'flour and bicarb (baking soda)'
DRY_BP = 'flour and baking powder'
STIR = lambda add, dry=DRY: f'Stir in the {dry}, then the {add}, until just combined.'
ROLL = 'Roll into 16 equal balls; set 8 on each tray, 5 cm (2 in) apart.'
BAKE = 'Bake 10–12 minutes, until golden at the edges and soft in the middle; cool on the trays 10 minutes.'
BAKE_DARK = 'Bake 10–12 minutes, until set at the edges and soft in the middle; cool on the trays 10 minutes.'
BAKE_CRACK = 'Bake 10–12 minutes, until set at the edges and cracked on top; cool on the trays 10 minutes.'

BUT, SUG = ['Salted butter, softened', '115 g', ''], ['Light brown soft sugar', '150 g', '']
EGG, VAN, BICARB = ['Egg (medium)', '1', '1'], ['Vanilla extract', '4 g', ''], ['Bicarbonate of soda', '3 g', '']
BP = ['Baking powder', '4 g', '']   # caster-sugar doughs have no acid for bicarb (review cookies r1#15)
FLOUR = lambda g: ['Plain (all-purpose) flour', f'{g} g', '']
BASE = [BUT, SUG, EGG, VAN, FLOUR(200), BICARB]


def card(n, photo, title, short, tagline, base, extra, method, notes, label='Add-ins & finish'):
    return {'n': n, 'photo': photo, 'title': list(title), 'short': short, 'tagline': tagline, 'base': base,
            'sauce': extra, 'sauce_label': label, 'method': method, 'notes': notes}


R = [
    card('01', '01_chocchip.jpg', ('Chocolate', 'Chip'), 'Chocolate Chip', 'The classic: golden edges and a soft, chewy middle.',
         BASE, [['Dark chocolate chips', '150 g', ''], ['Sea salt flakes', 'to finish', 'to finish']],
         [OVEN, BEAT(), STIR('chocolate chips'), ROLL, BAKE],
         ['Chill the dough 30 minutes for thicker, chewier cookies.',
          'Unsalted butter works too: add a pinch of salt with the flour.',
          'Keep a few chips back for the top and plate; add salt flakes out of the oven.']),
    card('02', '02_doublechoc.jpg', ('Double', 'Chocolate'), 'Double Chocolate', 'Deep cocoa dough packed with dark chocolate chunks.',
         [BUT, SUG, EGG, FLOUR(170), ['Cocoa powder', '28 g', ''], BICARB],
         [['Dark chocolate chunks', '150 g', ''], ['Bar chocolate (dark)', '20 g', '']],
         [OVEN, BEAT('the egg'), STIR('chocolate chunks', 'flour, cocoa and bicarb (baking soda)'), ROLL, BAKE_DARK],
         ['Take them out while the middles look underdone: they firm as they cool.',
          'Use cocoa powder, not drinking chocolate, which is mostly sugar.',
          'Snap the bar chocolate into a few shards and set them beside each stack.']),
    card('03', '03_whitechocrasp.jpg', ('White Choc', '& Raspberry'), 'White Choc Raspberry',
         'Creamy white chocolate with sharp bursts of raspberry.',
         BASE, [['White chocolate chunks', '120 g', ''], ['Freeze-dried raspberries', '14 g', ''],
                ['Fresh raspberries', 'to finish', 'to finish']],
         [OVEN, BEAT(), f'Stir in the {DRY}, then the chocolate and freeze-dried raspberries.', ROLL, BAKE],
         ['Crumble the freeze-dried raspberries in gently so they stay in pieces.',
          'Fresh raspberries are too wet for the dough: keep them for serving.',
          'Serve with 2 fresh raspberries beside each stack.']),
    card('04', '04_oatraisin.jpg', ('Oatmeal', 'Raisin'), 'Oatmeal Raisin', 'Nubbly rolled oats, plump raisins and warm cinnamon.',
         [BUT, SUG, EGG, FLOUR(120), ['Rolled oats', '90 g', ''], BICARB],
         [['Raisins', '112 g', ''], ['Ground cinnamon', '3 g', '']],
         [OVEN, BEAT('the egg'), 'Stir in the flour, oats, cinnamon and bicarb (baking soda), then the raisins.',
          ROLL, BAKE],
         ['Use rolled (porridge) oats, not instant oats, for a chewy bite.',
          'Soak the raisins in hot water 10 minutes and pat dry for plumper fruit.',
          'Keep a few raisins back in step 3 and pile them beside the stack to serve.']),
    card('05', '05_peanutbutter.jpg', ('Peanut', 'Butter'), 'Peanut Butter', 'Soft and nutty, with a fork pattern on top.',
         [['Salted butter, softened', '75 g', ''], ['Smooth peanut butter', '120 g', ''], SUG, EGG, FLOUR(180), BICARB],
         [['Roasted peanuts, halved', 'to finish', 'to finish']],
         [OVEN, 'Beat the butter, peanut butter and sugar 2 minutes, until creamy; beat in the egg.',
          f'Stir in the {DRY}, until just combined.',
          'Roll into 16 equal balls, 8 on each tray, 5 cm (2 in) apart; press a pattern into each with a fork.', BAKE],
         ['Use a no-stir peanut butter: natural ones make the dough oily.',
          'Dip the fork in flour between cookies so it does not stick.',
          'Scatter a few halved peanuts beside each stack to serve.']),
    card('06', '06_snickerdoodle.jpg', ('Snickerdoodle', 'Cookies'), 'Snickerdoodle', 'Pale, soft and rolled in a sparkle of cinnamon sugar.',
         [BUT, ['Caster (superfine) sugar', '150 g', ''], EGG, VAN, FLOUR(220), BP],
         [['Granulated sugar', '25 g', ''], ['Ground cinnamon', '5 g', ''], ['Cinnamon stick', '1', '1']],
         [OVEN, BEAT(), f'Stir in the {DRY_BP}, until just combined.',
          'Mix the granulated sugar and cinnamon; roll 16 equal balls in it, 8 on each tray, 5 cm (2 in) apart.',
          'Bake 10–12 minutes, until pale golden at the edges and crackled on top; cool on the trays 10 minutes.'],
         ['Take them out while still pale: they stay soft and chewy.',
          'Granulated sugar gives the coating its sparkle; caster would melt in.',
          'Lay a cinnamon stick beside the stack to serve.']),
    card('07', '07_saltedcaramel.jpg', ('Salted', 'Caramel'), 'Salted Caramel', 'Pools of melting caramel and flakes of sea salt.',
         BASE, [['Soft caramel sweets', '150 g', ''], ['Sea salt flakes', 'to finish', 'to finish'],
                ['Hard caramel sweets', 'to finish', 'to finish']],
         [OVEN, BEAT(), f'Stir in the {DRY}, then 100 g (3½ oz) of the soft caramels, chopped.',
          'Roll into 16 equal balls, 8 on each tray, 5 cm (2 in) apart; press a piece of the rest on top of each.', BAKE],
         ['Chop the soft caramels with an oiled knife so they do not stick.',
          'Soft caramels melt into pools; keep hard ones for serving, as they burn.',
          'Add salt flakes as they leave the oven, and a piece of hard caramel beside.']),
    card('08', '08_lemoncrinkle.jpg', ('Lemon', 'Crinkle'), 'Lemon Crinkle', 'Zesty and soft, with snowy white cracks.',
         [BUT, ['Caster (superfine) sugar', '150 g', ''], EGG, ['Lemon, zested', '1', '1'], FLOUR(210), BP],
         [['Icing sugar', '38 g', ''], ['Fresh lemon, in wedges', 'to finish', 'to finish']],
         [OVEN, BEAT('the egg and lemon zest'), f'Stir in the {DRY_BP}, until just combined.',
          'Roll 16 equal balls thickly in the icing sugar; set 8 on each tray, 5 cm (2 in) apart.', BAKE_CRACK],
         ['Roll the balls twice in the icing (powdered) sugar for wide white cracks.',
          'Zest only the yellow skin of the lemon: the white pith is bitter.',
          'Serve with a wedge of lemon beside the stack.']),
    card('09', '09_redvelvet.jpg', ('Red', 'Velvet'), 'Red Velvet', 'Deep red, cocoa-kissed and studded with white chocolate.',
         [BUT, SUG, EGG, FLOUR(185), ['Cocoa powder', '15 g', ''], BICARB],
         [VAN, ['Red food colouring gel', '5 g', ''], ['White chocolate chips', '120 g', '']],
         [OVEN, BEAT('the egg, vanilla and colouring'),
          STIR('white chocolate chips', 'flour, cocoa and bicarb (baking soda)'), ROLL, BAKE_DARK],
         ['Use gel colouring (coloring): liquid colouring turns them pink, not red.',
          'The little cocoa gives red velvet its gentle chocolate taste.',
          'Keep a few white chocolate chips back in step 3 to set beside each stack.'], label='Flavour & add-ins'),
    card('10', '10_ginger.jpg', ('Ginger', 'Molasses'), 'Ginger Molasses', 'Spicy and chewy, with a crackled sugar crust.',
         [BUT, ['Dark brown soft sugar', '140 g', ''], ['Black treacle', '40 g', ''], EGG, FLOUR(220), BICARB],
         [['Ground ginger', '5 g', ''], ['Granulated sugar', '25 g', ''], ['Crystallised ginger', 'to finish', 'to finish']],
         [OVEN, 'Beat the butter, sugar and treacle 2 minutes, until smooth and creamy; beat in the egg.',
          'Stir in the flour, ground ginger and bicarb (baking soda), until just combined.',
          'Roll 16 equal balls in the granulated sugar; set 8 on each tray, 5 cm (2 in) apart.', BAKE_CRACK],
         ['Black treacle is molasses in the US: weigh it straight into the bowl.',
          'Add 1 tsp ground cinnamon with the ginger for a warmer spice.',
          'Serve with 3 cubes of crystallised ginger beside each stack.'], label='Spice & coating'),
    card('11', '11_matcha.jpg', ('Matcha', 'White Choc'), 'Matcha White Choc', 'Soft green tea cookies with creamy white chocolate.',
         [BUT, ['Caster (superfine) sugar', '150 g', ''], EGG, FLOUR(190), ['Matcha powder', '12 g', ''], BP],
         [['White chocolate chunks', '150 g', ''], ['Extra matcha, to dust', 'to finish', 'to finish']],
         [OVEN, BEAT('the egg'), STIR('white chocolate', 'flour, matcha and baking powder'), ROLL, BAKE_DARK],
         ['Caster sugar keeps the green bright; brown sugar dulls it.',
          'Culinary-grade matcha is cheaper and bolder for baking.',
          'Sift a little matcha on the plate beside the stack to serve.']),
    card('12', '12_cranpecan.jpg', ('Cranberry', 'Pecan'), 'Cranberry Pecan', 'Tart red cranberries and buttery pecans.',
         BASE, [['Dried cranberries', '113 g', ''], ['Pecans, chopped', '60 g', ''], ['Whole pecan halves', 'to finish', 'to finish']],
         [OVEN, BEAT(), STIR('cranberries and chopped pecans'), ROLL, BAKE],
         ['Toast the chopped pecans in a dry pan on a medium heat 3 minutes; cool first.',
          'Dried cherries work in place of the cranberries.',
          'Serve with 2 whole pecan halves beside each stack.']),
    card('13', '13_smores.jpg', ("S'mores", 'Cookies'), "S'mores", 'Melting marshmallow, chocolate and biscuit crumbs.',
         BASE, [['Milk chocolate chunks', '100 g', ''], ['Digestives, crushed', '66 g', ''], ['Mini marshmallows', '50 g', ''],
                ['Large marshmallows', 'to finish', 'to finish']],
         [OVEN, BEAT(), STIR('chocolate and crushed digestives'),
          'Roll into 16 equal balls, 8 on each tray, 5 cm (2 in) apart; press the mini marshmallows on top.', BAKE],
         ['Press the mini marshmallows in well so they melt rather than scorch.',
          'Digestives are the UK cousin of graham crackers: either works.',
          'Serve with 1 or 2 large marshmallows beside each stack, one toasted.']),
    card('14', '14_hazelnut.jpg', ('Hazelnut', 'Chocolate'), 'Hazelnut Chocolate', 'Swirls of chocolate hazelnut spread and toasted nuts.',
         [['Salted butter, softened', '75 g', ''], ['Choc hazelnut spread', '150 g', ''], ['Light brown soft sugar', '107 g', ''],
          EGG, FLOUR(200), BICARB],
         [['Hazelnuts, chopped', '60 g', ''], ['Whole hazelnuts', 'to finish', 'to finish']],
         [OVEN, 'Beat the butter, sugar and 100 g (⅓ cup) of the spread 2 minutes, until creamy; beat in the egg.',
          STIR('chopped hazelnuts'),
          'Roll into 16 equal balls, 8 on each tray, 5 cm (2 in) apart; swirl a little of the rest on top of each.', BAKE],
         ['Warm the kept spread 10 seconds in the microwave so it swirls easily.',
          'Toast whole hazelnuts in a dry pan 5 minutes, rub off the skins, then chop.',
          'Serve with a few whole hazelnuts beside and on top of each stack.']),
    card('15', '15_speculoos.jpg', ('Speculoos', 'Cookies'), 'Speculoos', 'Spiced caramel biscuit spread and crunchy crumbs.',
         [['Salted butter, softened', '75 g', ''], ['Speculoos spread', '96 g', ''], ['Light brown soft sugar', '107 g', ''],
          EGG, FLOUR(200), BICARB],
         [['Speculoos biscuits', '10', '10']],
         [OVEN, 'Beat the butter, sugar and spread 2 minutes, until pale and fluffy; beat in the egg.',
          f'Stir in the {DRY}, then 8 of the biscuits, crushed, until just combined.', ROLL, BAKE],
         ['Spiced caramel biscuits are sold as speculoos or Belgian biscuits.',
          'Crush the biscuits in a bag with a rolling pin, leaving small pieces.',
          'Stand one of the 2 left-over biscuits beside each serving.']),
]

content = {
    'dish': 'Cookies', 'series': '15 Cookies', 'serves': 'Makes 16', 'photos': 'assets/cookies',
    'cover': {'photo': 'cover.jpg', 'number': '15', 'title': 'Cookies', 'script': 'Made Easy',
              'subtitle': 'One easy dough, fifteen ways.', 'label': 'Recipe Cards',
              'meta': [{'icon': 'hat', 'main': 'Easy', 'sub': 'One dough'},
                       {'icon': 'clock', 'main': '25 min', 'sub': 'Plus cooling'},
                       {'icon': 'cards', 'main': '15 Recipes', 'sub': 'Full recipe cards'}],
              'swipe': 'Swipe for the full recipe cards'},
    'recipes': R,
    'closing': {'heading': 'Which one will you bake first?', 'save': 'Save this post for later',
                'follow': 'for more easy recipes, made simple.', 'share': 'Share it with someone who loves cookies.'},
    'accepted_warnings': [
        {'match': 'card 02: no garnish', 'reason': 'the shards sit beside the stack; made from the listed shard chocolate (tip 3)'},
        {'match': 'card 04: no garnish', 'reason': 'the kept raisins sit beside the stack (tip 3)'},
        {'match': 'card 09: no garnish', 'reason': 'the kept white chocolate chips sit beside the stack (tip 3)'},
        {'match': 'card 03: short 20 chars', 'reason': 'White Choc Raspberry fits the closing grid (checked on the render)'},
        {'match': 'card 15: no garnish', 'reason': 'one kept biscuit stands beside each stack (tip 3)'},
    ],
}
out = Path(__file__).resolve().parents[1] / 'content' / 'cookies.json'
out.write_text(json.dumps(content, ensure_ascii=False, indent=1) + '\n')
print('wrote', out, len(R), 'cards')
