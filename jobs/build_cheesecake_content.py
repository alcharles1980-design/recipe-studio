"""Writes content/cheesecake.json (D77-D79): 9 cheesecake styles, each a 20 cm (8 in) springform tin, serves 10. Cards
show one slice; the cover shows a whole uncut cake. Baked cheesecakes bake their eggs through (oven 160-220 C, set with a
slight wobble); no-bake ones use no eggs and set in the fridge 6 hours. US measures: tools/us_measures.py fill."""
import json
from pathlib import Path

CC = lambda g=600: ['Full-fat cream cheese', f'{g} g', '']
SUGAR = lambda g=150: ['Caster (superfine) sugar', f'{g} g', '']
EGGS = lambda n=3: ['Large eggs', str(n), str(n)]
SOUR = ['Soured cream', '150 g', '']
FLOUR = lambda g=15: ['Plain (all-purpose) flour', f'{g} g', '']
VAN = ['Vanilla extract', '5 g', '']
DIG = lambda g=150: ['Digestives or grahams', f'{g} g', '']
BUTTER = lambda g=60: ['Butter, melted', f'{g} g', '']
HEAT = '160 °C (140 °C fan, 325 °F)'
BASE = lambda heat=HEAT: f'Heat oven to {heat}; press crushed digestives and butter into a 20 cm (8 in) springform.'
BEAT = lambda extra: f'Beat the cream cheese and sugar; add {extra}, then the eggs.'
BAKE = lambda m=55, pre='Pour onto the base; bake': f'{pre} {m} minutes, until set with a slight wobble in the centre.'
COOL = 'Oven off; cool 1 hour, door ajar; chill 4 hours.'


def card(n, photo, title, short, tagline, base, extra, method, notes):
    return {'n': n, 'photo': photo, 'title': list(title), 'short': short, 'tagline': tagline, 'base': base,
            'sauce': extra, 'sauce_label': 'Base & topping', 'method': method, 'notes': notes}


R = [
    card('01', '01_newyork.jpg', ('New York', 'Cheesecake'), 'New York', 'Dense, creamy and classic, with fresh strawberry sauce.',
         [CC(), SUGAR(), EGGS(), SOUR, FLOUR(), VAN],
         [DIG(), BUTTER(), ['Strawberries, hulled', '150 g', ''], ['Icing sugar', '20 g', '']],
         [BASE(),
          BEAT('the soured cream, vanilla and flour'),
          BAKE(),
          COOL,
          'Blend the strawberries and icing sugar; cut into 10 portions; add the sauce.'],
         ['Have the cream cheese and eggs at room temperature for a smooth, lump-free filling.',
          'Beat on low once the eggs go in: air bubbles make cracks.',
          'Wipe the knife with a hot, damp cloth between slices for clean cuts.']),
    card('02', '02_basque.jpg', ('Basque', 'Burnt Cheesecake'), 'Basque Burnt', 'Caramelised outside, soft and creamy inside.',
         [CC(), SUGAR(180), ['Large eggs, British Lion', '4', '4'], ['Double (heavy) cream', '250 g', ''], FLOUR()],
         [['Fine sea salt', '1.5 g', '']],
         ['Heat the oven to 220 °C (200 °C fan, 425 °F); line a 20 cm (8 in) springform with crumpled baking paper.',
          'Beat the cream cheese, sugar and salt; beat in the eggs one by one, then the cream.',
          'Sift in the flour and whisk until just smooth; pour into the tin.',
          'Bake 35 minutes, until deep brown on top with a loose wobble in the centre.',
          'Cool 2 hours in the tin, then chill 4 hours or more; cut into 10 portions.'],
         ['Let the paper stand 5 cm (2 in) above the rim: the cake rises, then sinks.',
          'The centre stays soft: use British Lion eggs, or pasteurised eggs outside the UK.',
          'For a softer middle, serve it at room temperature after chilling.']),
    card('03', '03_japanese.jpg', ('Japanese', 'Soufflé Cheesecake'), 'Japanese Soufflé', 'Light, airy and jiggly, like a cloud.',
         [CC(250), ['Whole milk', '100 g', ''], ['Butter', '50 g', ''], ['Large eggs, separated', '6', '6'], SUGAR(100), FLOUR(60)],
         [['Cornflour (cornstarch)', '20 g', ''], ['Lemon juice', '10 g', ''], ['Icing sugar', 'to finish', 'to finish']],
         [f'Heat the oven to {HEAT}; line and foil-wrap a 20 cm (8 in) springform.',
          'Melt the cream cheese, milk and butter on low until smooth; cool 5 minutes, just warm; add the yolks.',
          'Whisk in the flour, cornflour (cornstarch) and lemon juice. Whisk the whites and sugar to soft peaks.',
          'Fold in the whites in 3 parts; pour into the tin. Bake 70 minutes in a tray of just-boiled water.',
          'When risen and set, cool 30 minutes in the oven, door ajar; dust with icing sugar; cut 10 portions.'],
         ['Stop whisking at soft peaks: stiff whites make the cake crack and sink.',
          'Separate the eggs cold, then let the whites reach room temperature.',
          'Eat within 2 days, chilled; it is best on the day it is baked.']),
    card('04', '04_ricotta.jpg', ('Italian', 'Ricotta'), 'Italian Ricotta', 'Light, fresh ricotta with a hint of orange.',
         [['Ricotta', '600 g', ''], SUGAR(), EGGS(4), FLOUR(30), ['Orange, zest only', '1', '1'], VAN],
         [DIG(), BUTTER()],
         [BASE('170 °C (150 °C fan, 340 °F)'),
          'Beat the ricotta and sugar smooth; add the flour, vanilla and half the zest, grated, then the eggs.',
          BAKE(60),
          COOL,
          'Cut into 10 portions; peel the rest of the zest into curls on top.'],
         ['Drain the ricotta in a sieve for 30 minutes so the cake sets firmly.',
          'Ricotta gives a lighter, slightly grainy texture than cream cheese.',
          'Peel the zest curls with a vegetable peeler, leaving the white pith behind.']),
    card('05', '05_berry.jpg', ('No-Bake', 'Vanilla Berry'), 'Vanilla Berry', 'Silky, no-bake and crowned with fresh berries.',
         [CC(), ['Icing sugar', '100 g', ''], ['Double (heavy) cream', '300 g', ''], VAN],
         [DIG(200), BUTTER(90), ['Raspberries', '50 g', ''], ['Blueberries', '30 g', '']],
         ['Press crushed digestives and butter into a lined 20 cm (8 in) springform; chill 15 minutes.',
          'Beat the cream cheese, icing sugar and vanilla until smooth.',
          'Whip the cream to soft peaks; fold it into the cream cheese mixture.',
          'Spread over the base; chill at least 6 hours, or overnight, until set.',
          'Cut into 10 portions; top each with the raspberries and blueberries.'],
         ['Use full-fat cream cheese straight from the fridge so it sets firmly.',
          'No oven and no eggs: it sets in the fridge.',
          'Wash and dry the berries well just before serving.']),
    card('06', '06_chocolate.jpg', ('Chocolate', 'Cheesecake'), 'Chocolate', 'Rich and dark, on a crunchy chocolate base.',
         [CC(), SUGAR(120), ['Dark chocolate (70%)', '170 g', ''], EGGS(), SOUR, VAN],
         [['Choc digestives/grahams', '180 g', ''], BUTTER()],
         [BASE(),
          'Melt 150 g (5¼ oz) of the chocolate, chopped, over simmering water. Beat the cream cheese and sugar.',
          'Beat in the soured cream, vanilla and chocolate, then the eggs; pour onto the base.',
          'Bake 55 minutes, until set with a slight wobble; cool 1 hour in the oven, door ajar.',
          'Chill 4 hours; cut into 10 portions; top with shavings.'],
         ['Add the melted chocolate just warm, not hot, so the filling stays smooth.',
          'A warm knife gives the cleanest slices through the dense filling.',
          'Use chocolate with 70% cocoa for a rich, not-too-sweet flavour.']),
    card('07', '07_speculoos.jpg', ('Speculoos', 'No-Bake'), 'Speculoos', 'A spiced crumb base under a glossy caramel-spice top.',
         [CC(500), ['Icing sugar', '80 g', ''], ['Double (heavy) cream', '250 g', ''], ['Speculoos biscuit spread', '250 g', '']],
         [['Speculoos biscuits', '250 g', 'about 32'], BUTTER(80)],
         ['Set aside 10 biscuits; crush the rest, mix with the butter and press into a lined 20 cm (8 in) springform.',
          'Beat the cream cheese, icing sugar and half the biscuit spread until smooth.',
          'Whip the cream to soft peaks; fold it in. Spread over the base; chill at least 6 hours.',
          'Microwave the rest of the spread 20 seconds; pour it over the top and chill 30 minutes.',
          'Cut into 10 portions; stand a whole biscuit in each.'],
         ['Speculoos is a spiced caramel biscuit; Biscoff is the best-known brand.',
          'Warm the spread just until it pours; hot spread melts the filling.',
          'Smooth or crunchy spread both work in the filling.']),
    card('08', '08_caramel.jpg', ('Salted', 'Caramel'), 'Salted Caramel', 'Creamy cheesecake under glossy salted caramel.',
         [CC(), ['Light brown sugar', '150 g', ''], EGGS(), SOUR, FLOUR(), VAN],
         [DIG(), BUTTER(), ['Salted caramel sauce', '150 g', ''], ['Sea salt flakes', 'to finish', 'to finish']],
         [BASE(),
          BEAT('the soured cream, vanilla and flour'),
          BAKE(),
          COOL,
          'Spread the caramel on top, letting it drip; add salt flakes; cut into 10 portions.'],
         ['Use a thick, shop-bought salted caramel sauce so it sets on the cold cake.',
          'Light brown sugar gives the filling a gentle toffee flavour.',
          'Add the salt flakes just before serving so they stay crunchy.']),
    card('09', '09_lemon.jpg', ('Lemon', 'Swirl'), 'Lemon Swirl', 'Zesty baked cheesecake rippled with lemon curd.',
         [CC(), SUGAR(), EGGS(), SOUR, ['Lemon, zest and juice', '1', '1'], FLOUR()],
         [DIG(), BUTTER(), ['Lemon curd', '150 g', '']],
         [BASE(),
          'Beat the cream cheese, sugar and zest; add the soured cream, juice and flour, then the eggs.',
          'Pour onto the base; swirl in 100 g (¼ cup + 1 tbsp) curd. Bake 55 minutes, until set with a slight wobble.',
          COOL,
          'Spoon the other 50 g (2½ tbsp) curd on top in a swirl; cut into 10 portions.'],
         ['Swirl the curd lightly: a few passes give the prettiest ripples.',
          'Zest the lemon before you juice it.',
          'Shop-bought or homemade lemon curd both work.']),
]

LABELS = {'02': 'Seasoning', '03': 'Filling & topping', '04': 'Base', '05': 'Base & topping', '06': 'Base'}
for r in R:
    r['sauce_label'] = LABELS.get(r['n'], r['sauce_label'])

content = {
    'dish': 'Cheesecake', 'series': '9 Cheesecake Styles', 'serves': 'Serves 10', 'photos': 'assets/cheesecake',
    'cover': {'photo': 'cover.jpg', 'number': '9', 'title': 'Cheesecake Styles', 'script': 'Made Easy',
              'subtitle': 'New York to Basque, baked and no-bake.', 'label': 'Recipe Cards',
              'meta': [{'icon': 'hat', 'main': 'Easy', 'sub': 'Baked or no-bake'},
                       {'icon': 'clock', 'main': '30 min', 'sub': '+ bake and chill'},
                       {'icon': 'cards', 'main': '9 Recipes', 'sub': 'Full recipe cards'}],
              'swipe': 'Swipe for the full recipe cards'},
    'recipes': R,
    'closing': {'heading': 'Which one will you bake first?', 'save': 'Save this post for later',
                'follow': 'for more easy recipes, made simple.', 'share': 'Share it with your dessert buddy.'},
    'accepted_warnings': [
        {'match': 'card 01: no garnish', 'reason': 'the strawberry sauce from the list is the topping; the last step spoons it over'},
        {'match': 'card 02: no garnish', 'reason': 'a Basque cheesecake has no topping: the burnt top is the finish'},
        {'match': 'card 07: no garnish', 'reason': 'the whole biscuit on top comes from the listed biscuits (10 set aside in step 1)'},
        {'match': 'card 03: portion', 'reason': 'the 6 eggs are counted, not weighed: about 890 g in all, 89 g a slice'},
    ],
}
out = Path(__file__).resolve().parents[1] / 'content' / 'cheesecake.json'
out.write_text(json.dumps(content, ensure_ascii=False, indent=1) + '\n')
print('wrote', out, len(R), 'cards')
