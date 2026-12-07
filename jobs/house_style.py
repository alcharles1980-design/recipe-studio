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
