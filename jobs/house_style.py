"""House photo style (chosen by Albert, 7 Dec 2026): the reference post's format - seamless cream background, high
three-quarter view, plate filling the width, dessert in a pool of sauce, garnish on top - with OUR plating: a smooth
dome on a wide shallow ivory porcelain coupe plate with a thin gold rim. Prompts are built here so every dish matches.
"""

CAMERA = ('Hyper-realistic professional studio food photograph for a luxury cookbook, shallow depth of field with crisp '
          'focus on the dessert, true-to-life colour, real food textures, natural reflections and tiny real imperfections, '
          'not CGI, not illustrated, no text, no people, no hands, no camera equipment.')
FORMAT = ('Seamless plain warm ivory-cream background and tabletop of exactly the same soft colour, no props, nothing '
          'else in the frame. Camera about 35 degrees above the table looking down at the plate, which appears as a wide '
          'oval centred in the frame and filling about 85 percent of the frame width. Soft, even, diffused daylight from '
          'the upper left, a soft natural shadow under the plate. Elegant, calm, minimal catalogue style.')
PLATE = 'in the centre of a wide shallow ivory porcelain coupe plate with a thin gold rim'
PLATING = 'Garnished on top with Michelin-star restraint, small and precise, yet easy to copy at home:'
KEEP = ('Keep everything else exactly the same: the same smooth dome shape and size, the same gold-rimmed plate, the same '
        'cream background, lighting, shadows, framing and camera angle. Hyper-realistic food photograph.')

CARD = (1792, 896)    # recipe card photo band (2:1)
COVER = (1440, 1152)  # cover photo (5:4)


def master_prompt(dessert, sauce, garnish, extra=''):
    """dessert: e.g. 'a single vanilla bean panna cotta unmoulded from a smooth dome mould, ivory with ...'."""
    return (f'{CAMERA} A dessert: {dessert}, {PLATE}. It stands in a wide, even, glossy pool of {sauce} that fills the '
            f'well of the plate. {PLATING} {garnish} {extra} {FORMAT}').replace('  ', ' ')


def edit_prompt(dessert_look, sauce, garnish):
    return (f'Change only the dessert, its sauce and its garnish. The dessert becomes {dessert_look}. The sauce pool '
            f'becomes {sauce}, the same size and shape. Replace everything on top with {garnish}')


# --- Serving form 2: a small glass on the plate (Albert, D20, 7 Dec 2026 20:05 - the mousse post). Same background,
# angle, light and gold-rim plate as above; only the serving form changes.
GLASS = ('a small, clear, straight-sided glass tumbler about 8 cm tall and 7 cm wide, filled to about 1.5 cm below '
         'the rim, standing in the centre of a wide shallow ivory porcelain coupe plate with a thin gold rim; the plate '
         'is otherwise empty')
KEEP_GLASS = ('Keep everything else exactly the same: the same glass, its size and its fill level, the same '
              'gold-rimmed plate, the same cream background, lighting, shadows, framing and camera angle. '
              'Hyper-realistic food photograph.')


def glass_master_prompt(dessert, top, garnish, extra=''):
    """dessert: e.g. 'an airy dark chocolate mousse, deep cocoa brown'; top: the top layer or '' ."""
    return (f'{CAMERA} A dessert: {dessert}, served in {GLASS}. The mousse is visible through the glass, smooth against '
            f'the sides. {top} {PLATING} {garnish} {extra} {FORMAT}').replace('  ', ' ')


def glass_edit_prompt(dessert_look, top, garnish):
    return (f'Change only the mousse inside the glass, its top layer and its garnish. The mousse becomes '
            f'{dessert_look}. {top} Replace everything on top with {garnish}').replace('  ', ' ')


# --- Serving form 3: a shallow pasta bowl (Albert, D23, 7 Dec 2026 22:55 - the spaghetti post). Same background, angle
# and light; a wide ivory pasta bowl with a gold edge instead of the coupe plate; savoury food, so the camera line says
# "the food".
CAMERA_FOOD = CAMERA.replace('crisp focus on the dessert', 'crisp focus on the food')
BOWL = ('a wide, shallow ivory porcelain pasta bowl with a broad flat rim edged with a thin gold line, standing alone on '
        'the table')
BOWL_FORMAT = FORMAT.replace('looking down at the plate, which', 'looking down at the bowl, which').replace(
    'a soft natural shadow under the plate', 'a soft natural shadow under the bowl')
NEST = ('a neat, generous twirled nest of spaghetti in the centre of the bowl, the sauce coating every strand, the '
        "bowl's rim clean")
KEEP_BOWL = ('Keep everything else exactly the same: the same bowl, the same shape and size of the twirled spaghetti '
             'nest, the same cream background, lighting, shadows, framing and camera angle. Hyper-realistic food '
             'photograph.')


def pasta_master_prompt(pasta, garnish, extra=''):
    """pasta: e.g. 'spaghetti marinara: al dente spaghetti tossed in a glossy bright red tomato sauce'."""
    return (f'{CAMERA_FOOD} A pasta dish: {pasta}, served as {NEST}, in {BOWL}. {PLATING} {garnish} {extra} '
            f'{BOWL_FORMAT}').replace('  ', ' ')


def pasta_edit_prompt(pasta_look, garnish):
    return (f'Change only the sauce on the spaghetti and the garnish. The spaghetti becomes {pasta_look}. '
            f'Replace everything on top with {garnish}').replace('  ', ' ')


# --- Serving form 4: a folded omelette on the gold-rim plate (Albert, D27, 8 Dec 2026 00:49 - the omelette post).
# Same plate, background, angle and light as the desserts; savoury, so the camera line says "the food".
# Positive wording only (E: negations get drawn - "no browning" gave brown patches, v1 8 Dec 2026).
OMELETTE_HALFMOON = ('one large round omelette folded once in half into a plump half-moon lying flat, with one long '
                     'straight folded edge and one smoothly curved edge; its top is satiny, smooth and an even pale '
                     'lemon-yellow all over, softly glossy with melted butter; it lies in the centre of a wide shallow '
                     'ivory porcelain coupe plate with a thin gold rim, with clean ivory plate all around it')
OMELETTE_OVAL = ('a classic French omelette folded into a plump smooth oval with gently tapered, closed rounded ends and '
                 'the seam underneath; its top is satiny, smooth and an even pale lemon-yellow all over, softly glossy '
                 'with melted butter; it lies in the centre of a wide shallow ivory porcelain coupe plate with a thin '
                 'gold rim, with clean ivory plate all around it')
OMELETTE = OMELETTE_OVAL           # the model draws the French oval for either wording (v2, 8 Dec 2026); D27
# v1 edits (8 Dec 2026): unnamed texture became a honeycomb mesh and 4 of 11 opened into half-moons - name both (E159)
KEEP_OMELETTE = ('Keep everything else exactly the same: the same rolled oval omelette with one open end, in the same size '
                 'and position, with its soft, smooth cooked-egg surface, gentle creases and buttery sheen; the same '
                 'gold-rimmed plate, cream background, lighting, shadows, framing and camera angle. '
                 'Hyper-realistic food photograph.')


def omelette_master_prompt(omelette, filling, garnish, extra='', form=None):
    """omelette: e.g. 'a classic French herb omelette, flecked with fine green herbs'; filling: what shows at the edge."""
    return (f'{CAMERA_FOOD} A breakfast dish: {omelette}, {form or OMELETTE}. {filling} {PLATING} {garnish} {extra} '
            f'{FORMAT}').replace('  ', ' ')


def omelette_edit_prompt(omelette_look, filling, garnish):
    return (f'Change only the omelette\'s filling, its colour flecks and its garnish. The omelette becomes {omelette_look}. '
            f'{filling} Replace everything on top with {garnish}').replace('  ', ' ')


# --- Serving form 5: biryani, a neat mound on the gold-rim plate (Albert, D33, 8 Dec 2026). Positive wording only (E75).
BIRYANI = ('served as a neat, generous mound in the centre of a wide shallow ivory porcelain coupe plate with a thin gold rim, '
           'with clean ivory plate all around it; the mound is fluffy separate long grains of basmati rice, a natural mix '
           'of white grains and golden saffron-yellow grains, with a light scatter of crispy golden-brown fried onions')


def biryani_master_prompt(dish, showing, garnish, extra=''):
    """dish: e.g. 'a chicken biryani'; showing: what can be seen in the rice; garnish: what sits on top."""
    return (f'{CAMERA_FOOD} An Indian rice dish: {dish}, {BIRYANI}. {showing} {PLATING} {garnish} {extra} '
            f'{FORMAT}').replace('  ', ' ')


# --- Serving form 6: Thai curry in the gold-rimmed pasta bowl with a jasmine rice dome (Albert, D40, 8 Dec 2026).
# Positive wording only (E75).
RICE_DOME = ('a neat, smooth dome of fluffy white jasmine rice sits to one side of the bowl, and the curry fills the rest of '
             "the bowl around it, the bowl's rim clean")


def curry_master_prompt(curry, showing, garnish, extra=''):
    """curry: e.g. 'a Thai green chicken curry: a glossy pale green coconut sauce'; showing: what sits in the sauce."""
    return (f'{CAMERA_FOOD} A Thai dish: {curry}, in {BOWL}; {RICE_DOME}. {showing} {PLATING} {garnish} {extra} '
            f'{BOWL_FORMAT}').replace('  ', ' ')


# --- Serving form 7: cookies, a stack of three on the gold-rim plate (Albert, D44, 8 Dec 2026). Positive wording only (E75).
COOKIE_STACK = ('served as a neat stack of three identical round cookies, each about 8 cm across and 1.5 cm thick, the top '
                'two set slightly off-centre, in the centre of a wide shallow ivory porcelain coupe plate with a thin gold '
                'rim, with clean ivory plate all around the stack; homemade drop cookies with golden-brown edges, soft '
                'thick centres and a gently crackled top, every cookie whole')
COOKIE_PLATING = 'Finished with Michelin-star restraint, small and precise, yet easy to copy at home:'


def cookie_master_prompt(cookie, showing, garnish, extra=''):
    """cookie: e.g. 'chewy chocolate chip cookies'; showing: what shows in the dough; garnish: on top or beside."""
    return (f'{CAMERA} A baked treat: {cookie}, {COOKIE_STACK}. {showing} {COOKIE_PLATING} {garnish} {extra} '
            f'{FORMAT}').replace('crisp focus on the dessert', 'crisp focus on the cookies').replace('  ', ' ')


# --- Serving form 8: salad dressings, a small salad with a little glass jug of the dressing (Albert, D48, 8 Dec 2026).
# Positive wording only (E75).
SALAD_JUG = ('served as a small, neat, airy salad heaped in the centre of a wide shallow ivory porcelain coupe plate with a thin '
             'gold rim, with clean ivory plate all around it; a thin glossy drizzle of the dressing runs over the salad, and '
             'beside the salad on the plate stands one small clear glass jug, about 7 cm tall, two-thirds full of the dressing')


def dressing_master_prompt(dressing, salad, extra=''):
    """dressing: e.g. 'a classic French vinaigrette, golden and glossy with tiny flecks of shallot'; salad: what is on the plate."""
    return (f'{CAMERA_FOOD} A salad dressing: {dressing}, {SALAD_JUG}. The salad is {salad} {extra} '
            f'{FORMAT}').replace('  ', ' ')


# --- Serving form 9: an open burger on the gold-rim plate (Albert, D54, 8 Dec 2026). Positive wording only (E75).
# Patties are always drawn cooked right through (UK FSA: no pink in a burger at home).
OPEN_BURGER = ('served as an open burger in the centre of a wide shallow ivory porcelain coupe plate with a thin gold rim, '
               'with clean ivory plate all around it: the bottom half of a soft golden toasted bun, cut side up, carries a '
               'thick round patty, browned all over and cooked right through, with its toppings neatly on top; the top half '
               'of the bun rests on the plate, leaning against the side of the burger')


def burger_master_prompt(burger, patty, toppings, extra=''):
    """burger: e.g. 'a classic smashed beef burger'; patty: how the patty looks; toppings: what sits on the patty."""
    return (f'{CAMERA_FOOD} A burger: {burger}, {OPEN_BURGER}. {patty} {toppings} {extra} '
            f'{FORMAT}').replace('  ', ' ')


# --- Serving form 10: fried rice, a smooth dome turned out from a bowl onto the gold-rim plate (Albert, D59, 8 Dec 2026).
# Positive wording only (E75). Rice is always shown hot and freshly fried; meat and egg cooked through.
FRIED_RICE_DOME = ('served as a neat, smooth, round dome of fried rice, pressed into a bowl and turned out, about 13 cm across, '
                   'in the centre of a wide shallow ivory porcelain coupe plate with a thin gold rim, with clean ivory plate '
                   'all around it; the dome is made of separate glossy wok-fried grains of rice with small pieces of the '
                   'other ingredients showing all over its surface')


def fried_rice_master_prompt(dish, showing, garnish, extra=''):
    """dish: e.g. 'a classic egg fried rice'; showing: the rice colour and what shows in it; garnish: on top of the dome."""
    return (f'{CAMERA_FOOD} An Asian rice dish: {dish}, {FRIED_RICE_DOME}. {showing} {PLATING} {garnish} {extra} '
            f'{FORMAT}').replace('  ', ' ')


# --- Serving form 11: couscous, a loose fluffy mound on the gold-rim plate (Albert, D65, 10 Dec 2026). Positive wording.
COUSCOUS_MOUND = ('served as a generous, loose, fluffy mound of couscous, about 15 cm across, in the centre of a wide '
                  'shallow ivory porcelain coupe plate with a thin gold rim, with clean ivory plate all around it; light, '
                  'separate, tiny grains with the other ingredients mixed through and showing on the surface')
# Note (10 Dec 2026): this wording draws even, round pearl-sized beads (giant couscous, D69). Naming 'giant couscous'
# pearls in the prompt drew a mix of fine grains and large balls (couscous_retake1), so keep this wording.


def couscous_master_prompt(dish, showing, garnish, extra=''):
    """dish: e.g. 'a lemon and herb couscous'; showing: colour and what is mixed in; garnish: on top of the mound."""
    return (f'{CAMERA_FOOD} A North African-style grain dish: {dish}, {COUSCOUS_MOUND}. {showing} {PLATING} {garnish} '
            f'{extra} {FORMAT}').replace('  ', ' ')


# --- Serving form 12: fried chicken with a dip (Albert, D71, 10 Dec 2026). Positive wording only.
FRIED_CHICKEN = ('served as a generous pile of crisp fried chicken pieces on the left and centre of a wide shallow ivory '
                 'porcelain coupe plate with a thin gold rim, with a small round ivory dip bowl with a thin gold rim, '
                 'filled with the dip, sitting on the plate at the front right; clean ivory plate around them')


def fried_chicken_master_prompt(dish, chicken, dip, garnish, extra=''):
    """dish: e.g. 'Southern fried chicken'; chicken: look of the pieces; dip: what fills the bowl; garnish: on top."""
    return (f'{CAMERA_FOOD} A fried chicken dish: {dish}, {FRIED_CHICKEN}. {chicken} The dip bowl holds {dip} {PLATING} '
            f'{garnish} {extra} {FORMAT}').replace('  ', ' ')


# --- Serving form 13: cheesecake slice (Albert, D77, 10 Dec 2026). Cards: one slice; cover: the whole uncut cake.
CHEESECAKE_SLICE = ('served as one neat triangular slice of cheesecake, about 8 cm tall at the back, standing on a wide shallow '
                    'ivory porcelain coupe plate with a thin gold rim, its cut side facing the camera to show the clean layers; '
                    'clean ivory plate around it')
CHEESECAKE_WHOLE = ('served as one whole round cheesecake, uncut, about 20 cm across, on a wide shallow ivory porcelain coupe '
                    'plate with a thin gold rim, its smooth sides and top fully intact')


def cheesecake_master_prompt(dish, look, garnish, extra='', whole=False):
    """dish: e.g. 'New York baked cheesecake'; look: filling, top and base; garnish: on top of the slice."""
    form = CHEESECAKE_WHOLE if whole else CHEESECAKE_SLICE
    return (f'{CAMERA_FOOD} A dessert: {dish}, {form}. {look} {PLATING} {garnish} {extra} {FORMAT}').replace('  ', ' ')
