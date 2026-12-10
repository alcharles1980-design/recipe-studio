"""The caption pack: a good pack passes; every known caption fault is caught (catalogue E100-E107)."""
import copy
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import caption  # noqa: E402

CAP, CONTENT = caption.load(ROOT / 'content' / 'pannacotta_caption.json')


def run(change):
    cap = copy.deepcopy(CAP)
    change(cap)
    return caption.check(cap, CONTENT)


def test_good_pack_passes():
    fails, warns = caption.check(CAP, CONTENT)
    assert fails == [] and warns == []


# (error id, fault, how to break the good pack, text the check must print) - read by tools/errors.py check
CATCHES = [
    ('E102', 'six hashtags', lambda c: c['hashtags'].append('#dessert'), 'hashtags'),
    ('E102', 'hashtag with capitals', lambda c: c['hashtags'].__setitem__(0, '#PannaCotta'), 'lower-case'),
    ('E102', 'a hashtag hidden in the text', lambda c: c.__setitem__('intro', c['intro'] + ' #yum'), '6 hashtags'),
    ('E103', 'a slide with no alt text', lambda c: c['alt_text'].pop('05_espresso.png'), 'no alt text'),
    ('E103', 'alt text too long', lambda c: c['alt_text'].__setitem__('02_vanilla.png', 'Vanilla panna cotta ' * 6), 'characters'),
    ('E103', 'alt text for the wrong flavour', lambda c: c['alt_text'].__setitem__('04_pistachio.png', 'Mango panna cotta in mango sauce. Recipe card.'), 'flavour'),
    ('E103', 'alt text without the dish', lambda c: c['alt_text'].__setitem__('07_mango.png', 'Mango dessert in mango sauce. Recipe card.'), 'name the dish'),
    ('E104', 'caption too long', lambda c: c.__setitem__('intro', 'x' * 2100), 'caption'),
    ('E105', 'hook too long', lambda c: c.__setitem__('hook', 'Panna cotta ' + 'and so on ' * 14), 'hook'),
    ('E105', 'hook without the dish', lambda c: c.__setitem__('hook', '10 creamy desserts for any night of the week.'), 'name the dish'),
    ('E106', 'unbacked claim', lambda c: c.__setitem__('intro', 'Healthy, guilt-free and foolproof.'), 'cannot back'),
    ('E107', 'no send or share ask', lambda c: c.__setitem__('save', 'Save this for later.'), 'send or share'),
    ('E107', 'no question', lambda c: c.__setitem__('question', 'Tell me in the comments.'), 'question'),
]
WARNS = [
    ('E102', 'no dish + recipe-kind hashtag', lambda c: c.__setitem__('hashtags', ['#pannacotta', '#dessertrecipes', '#easydesserts', '#nobakedessert', '#italiandessert']), 'recipe-kind'),
    ('E103', 'cover alt text without the time', lambda c: c['alt_text'].__setitem__('01_cover.png', 'Cover: 10 Panna Cotta Variations recipe cards, a vanilla panna cotta in caramel.'), "cover's time"),
    ('E103', 'card alt text not saying recipe card', lambda c: c['alt_text'].__setitem__('07_mango.png', 'Mango panna cotta in mango sauce, topped with mango cubes and mint.'), 'recipe card'),
]


@pytest.mark.parametrize('eid, fault, change, expect', CATCHES)
def test_caption_catches(eid, fault, change, expect):
    fails, _ = run(change)
    assert any(expect in f for f in fails), (fault, fails)


@pytest.mark.parametrize('eid, fault, change, expect', WARNS)
def test_caption_warns(eid, fault, change, expect):
    fails, warns = run(change)
    assert any(expect in w for w in warns), (fault, warns)


def test_allergen_line_is_built_from_the_cards():
    """E100: milk on every card, pistachio on one, soy where there is chocolate, gelatin -> not vegetarian, caffeine."""
    line = caption.allergen_line(CONTENT)
    assert 'milk (every recipe)' in line and 'tree nuts - pistachio (Pistachio)' in line
    assert 'soy in most chocolate (Dark Chocolate, Espresso, Matcha, Passion Fruit)' in line
    assert 'not vegetarian' in line and 'Caffeine: Dark Chocolate, Espresso, Matcha.' in line
    assert caption.allergen_line(CONTENT) in caption.caption_text(CAP, CONTENT)


def test_allergen_line_finds_egg_and_gluten():
    """E100: a tiramisu-style card gets eggs and gluten."""
    c = copy.deepcopy(CONTENT)
    c['recipes'][0]['base'].append(['Egg yolks (large, pasteurised)', '4', '4'])
    c['recipes'][0]['sauce'].append(['Ladyfingers (savoiardi)', '200 g', '7 oz'])
    line = caption.allergen_line(c)
    assert 'eggs (Vanilla & Caramel)' in line and 'gluten (Vanilla & Caramel)' in line


def test_flavour_list_matches_the_cards():
    """E105: the caption's flavour list is generated from the cards' short names, in order."""
    text = caption.caption_text(CAP, CONTENT)
    for i, r in enumerate(CONTENT['recipes'], 1):
        assert f"{i}. {r['short']}" in text


def test_posting_checklist_has_the_ai_label():
    """E101: every posting checklist tells the poster to switch the AI label on."""
    assert 'AI label: ON' in caption.posting_md(CAP, CONTENT)


def card_with(*names):
    return {'recipes': [{'short': 'X', 'base': [[n, '1 g', ''] for n in names], 'sauce': []}]}


def test_allergens_count_every_match_and_plant_milks():
    """E100 (review r7): dark chocolate has caffeine, white chocolate none; peanut butter is peanuts, not milk;
    almond and coconut milk are not dairy; Marsala is alcohol."""
    a = caption.allergens(card_with('Dark chocolate (70%)'))
    assert 'caffeine' in a and 'soy' in a
    assert 'caffeine' not in caption.allergens(card_with('White chocolate, chopped'))
    assert caption.allergens(card_with('Peanut butter')) == {'peanuts': ['X']}
    assert caption.allergens(card_with('Almond milk')) == {'almond': ['X']}
    assert caption.allergens(card_with('Coconut milk (full-fat)')) == {}
    assert 'alcohol' in caption.allergens(card_with('Marsala wine'))
    assert 'milk' in caption.allergens(card_with('Heavy cream (35%)'))
    # review r8 notes
    assert caption.allergens(card_with("Goat's cheese")) == {'milk': ['X'], 'rennet_often': ['X']}   # dressing r1#19
    assert set(caption.allergens(card_with('Whipped cream, toasted almonds'))) == {'milk', 'almond'}
    assert caption.allergens(card_with('Cocoa butter')) == {}
    assert caption.allergens(card_with('Biscuit crumbs')) == {'gluten': ['X']}
    assert 'caffeine' in caption.allergens(card_with('Bittersweet chocolate'))
    assert 'alcohol' in caption.allergens(card_with('Kirsch'))
    assert 'milk' in caption.allergens(card_with('Crème fraîche'))
    # review r9 notes
    assert caption.allergens(card_with('Cornflour')) == {} and caption.allergens(card_with('Rice flour')) == {}
    assert caption.allergens(card_with('Plain flour')) == {'gluten': ['X']}
    assert caption.allergens(card_with('Cream of tartar')) == {}
    assert caption.allergens(card_with('Butterfly pea flower')) == {}
    assert 'gluten' in caption.allergens(card_with('Rolled oats'))
    assert 'gluten' in caption.allergens(card_with('Wafer rolls')) and 'praline' in caption.allergens(card_with('Praline'))


def test_posting_steps_say_how():
    """E109 (review r7): saving the files to the phone, the order, the 3:4 check, where the AI label is."""
    md = caption.posting_md(CAP, CONTENT)
    for must in ("phone's gallery", 'in this order', 'big number printed at the top of each', 'check the preview is 3:4',
                 'not the file name', 'before you tap', 'More options', 'Greattests/qrl-exp0070-job',
                 'tap it to see it full size', '"Pick 1" text into the 1st', 'also holds caption.txt'):
        assert must in md, must
    assert '<dish>' not in md                                    # review r8 #1: no placeholder left in
    for r in CONTENT['recipes']:                                 # review r9 #1: every printed title, in order
        assert f"{r['n']} {' '.join(r['title'])}" in md


def test_alt_text_file_puts_the_file_name_on_its_own_line():
    """E103 (review r7): only the text gets pasted, never the file name."""
    lines = caption.alt_text_file(CAP, CONTENT).splitlines()
    assert lines[0] == 'Pick 1 - cover (10 Panna Cotta) (01_cover.png)' and lines[1] == CAP['alt_text']['01_cover.png']
    # review r9 #2: pick 2 is card 01 (file 02_...), so numbers never shift by one
    assert lines[3] == 'Pick 2 - card 01 Vanilla Bean & Salted Caramel (02_vanilla.png)'
    assert lines[-2].startswith('Pick 12 - closing slide')


def test_caption_name_is_used_in_the_flavour_list():   # E137
    c = copy.deepcopy(CONTENT)
    c['recipes'][0]['caption_name'] = 'Vanilla Bean & Salted Caramel'
    assert caption.flavour_list(c).splitlines()[0] == '1. Vanilla Bean & Salted Caramel'
    c['recipes'][1]['caption_name'] = 'Dark Chocolate & Sea Salt'          # a card the allergen line names (soy)
    assert 'Dark Chocolate & Sea Salt' in caption.allergen_line(c)


def test_savoury_allergens():   # spaghetti post: pasta, hard cheese + rennet, fish, pine nuts
    c = copy.deepcopy(CONTENT)
    c['recipes'][0]['sauce'] = [['Spaghetti', '400 g', '14 oz'], ['Anchovy fillets, chopped', '6', '6']]
    c['recipes'][1]['sauce'] = [['Parmesan, finely grated', '50 g', '½ cup'], ['Pine nuts', '30 g', '¼ cup']]
    a = caption.allergens(c)
    first, second = c['recipes'][0]['short'], c['recipes'][1]['short']
    assert first in a['gluten'] and first in a['fish']
    assert second in a['rennet'] and second in a['milk'] and second in a['pine nuts']
    line = caption.allergen_line(c)
    assert 'animal rennet (not vegetarian)' in line and 'fish (' in line and 'pine nuts (' in line


def test_rennet_line_names_the_cheeses():   # omelette post: Gruyere / Emmental named, not a stock phrase
    c = {'recipes': [{'name': 'Mushroom', 'short': 'Mushroom', 'base': [['Large eggs', '3', '3']], 'sauce': [['Gruyère, grated', '30 g', '⅓ cup']]},
                     {'name': 'Ham', 'short': 'Ham', 'base': [['Large eggs', '3', '3']], 'sauce': [['Emmental, grated', '30 g', '⅓ cup']]},
                     {'name': 'Plain', 'short': 'Plain', 'base': [['Large eggs', '3', '3']], 'sauce': []}]}
    line = caption.allergen_line(c)
    assert 'Gruyère and Emmental are made with animal rennet (not vegetarian): Mushroom, Ham.' in line
    assert 'Parmesan' not in line


def test_posting_steps_count_the_slides():   # E109, omelette r1#3: 14 slides, not a typed 12
    c = json.loads((ROOT / 'content' / 'omelette.json').read_text())
    md = caption.posting_md({}, c)
    n = len(caption.slides(c))
    assert n == 14
    assert f'"Pick {n}" into the last' in md and f'{n}-slide' in md and '"Pick 12" into the last' not in md


def test_caption_pregnancy_advice_keeps_the_condition():   # E160, omelette r1#1-2
    c = json.loads((ROOT / 'content' / 'omelette.json').read_text())
    cap = json.loads((ROOT / 'content' / 'omelette_caption.json').read_text())
    bad = copy.deepcopy(cap)
    bad['tips'][-1] = "Pregnant? Use hot-smoked salmon and a rindless goat's cheese (NHS advice)."
    fails, _ = caption.check(bad, c)
    assert any('E160' in f and 'pasteurised' in f for f in fails) and any('E160' in f and 'steaming' in f for f in fails)


def test_feta_rennet_note():   # omelette r1#29: feta is often made with animal rennet (brand-dependent)
    c = {'recipes': [{'name': 'Spinach', 'short': 'Spinach', 'base': [['Large eggs', '3', '3']], 'sauce': [['Feta, crumbled', '40 g', '¼ cup']]}]}
    line = caption.allergen_line(c)
    assert 'Feta is often made with animal rennet too; vegetarians check the label: every recipe.' in line


def test_biryani_allergens():   # biryani post: white fish -> fish; shop-bought crispy onions -> gluten
    c = {'recipes': [{'name': 'Fish', 'short': 'Fish', 'base': [['Firm white fish fillets', '500 g', '1 lb 2 oz']],
                      'sauce': [['Crispy fried onions', '30 g', '½ cup']]}]}
    a = caption.allergens(c)
    assert a['fish'] == ['Fish'] and a['gluten'] == ['Fish']


def test_biryani_allergen_notes():   # biryani r1#28: gluten source named; spice mixes can hold mustard
    c = {'recipes': [{'name': 'Chicken', 'short': 'Chicken', 'base': [['Biryani spice mix', '15 g', '2½ tbsp']],
                      'sauce': [['Crispy fried onions', '30 g', '½ cup']]}]}
    line = caption.allergen_line(c)
    assert 'gluten is in shop-bought crispy fried onions' in line and 'can contain mustard' in line


def test_thai_curry_allergens():   # Thai curry post: fish sauce -> fish; soy sauce -> soy + gluten; pastes hide shrimp
    c = {'recipes': [{'name': 'Tofu', 'short': 'Tofu', 'base': [['Firm tofu, cubed', '400 g', '14 oz'], ['Thai green curry paste', '60 g', '4 tbsp']],
                      'sauce': [['Soy sauce', '30 g', '2 tbsp']]},
                     {'name': 'Chicken', 'short': 'Chicken', 'base': [['Fish sauce', '30 g', '2 tbsp']], 'sauce': []}]}
    line = caption.allergen_line(c)
    assert 'fish (Chicken)' in line and 'soy (Tofu)' in line and 'gluten (Tofu)' in line
    assert 'chocolate' not in line and 'shrimp paste' in line


def test_names_dish_plural_and_order():   # E103/E105: "Thai Curries", "Thai green curry" name the dish
    assert caption.names_dish('12 Thai Curries made easy', 'Thai Curry')
    assert caption.names_dish('Thai green chicken curry with rice', 'Thai Curry')
    assert not caption.names_dish('Green chicken curry with rice', 'Thai Curry')
    assert caption.names_dish('10 Panna Cotta Variations', 'Panna Cotta')


def test_panang_paste_peanut_note():   # review r1: panang pastes usually contain peanuts
    c = {'recipes': [{'name': 'Panang', 'short': 'Panang', 'base': [['Thai panang curry paste', '60 g', '4 tbsp']], 'sauce': []}]}
    assert 'Panang paste often contains peanuts: check the label' in caption.allergen_line(c)


def test_e171_rice_safety_line():   # E171: cooked rice on a card needs the leftover-rice line in the caption tips
    import copy, json
    content = json.load(open('content/thaicurry.json'))
    cap = json.load(open('content/thaicurry_caption.json'))
    assert not [f for f in caption.check(cap, content)[0] if 'E171' in f]
    cap = copy.deepcopy(cap); cap['tips'] = [t for t in cap['tips'] if 'reheat' not in t]
    assert [f for f in caption.check(cap, content)[0] if 'E171' in f]


def test_crispy_shallots_gluten():   # E179, Thai curry r2#1: crispy fried shallots are often floured
    c = {'recipes': [{'name': 'Yellow', 'short': 'Yellow', 'base': [], 'sauce': [['Crispy fried shallots', '15 g', '½ cup']]},
                     {'name': 'Red', 'short': 'Red', 'base': [['Pumpkin, in chunks', '600 g', '4 cups']], 'sauce': []}]}
    line = caption.allergen_line(c)
    assert 'gluten (Yellow)' in line and 'wheat flour' in line


def test_stock_celery_note():   # E179, Thai curry r3#1: shop-bought stock usually contains celery
    c = {'recipes': [{'name': 'Jungle', 'short': 'Jungle', 'base': [['Chicken stock', '500 g', '2 cups']], 'sauce': []},
                     {'name': 'Red', 'short': 'Red', 'base': [['Pumpkin, in chunks', '600 g', '4 cups']], 'sauce': []}]}
    assert 'stock often contains celery (Jungle)' in caption.allergen_line(c)


def test_marshmallow_gelatin_and_speculoos_soy():   # E179, cookie post
    c = {'recipes': [{'name': 'Smores', 'short': "S'mores", 'base': [], 'sauce': [['Mini marshmallows', '50 g', '1 cup']]},
                     {'name': 'Spec', 'short': 'Speculoos', 'base': [['Speculoos spread', '96 g', '6 tbsp']], 'sauce': []}]}
    line = caption.allergen_line(c)
    assert "Gelatin in S'mores (not vegetarian)" in line and 'can contain soy (Speculoos)' in line


def test_plural_dish_hashtag():   # E102: dish 'Cookies' accepts #cookierecipe
    import json
    content = json.load(open('content/cookies.json')); cap = json.load(open('content/cookies_caption.json'))
    fails, warns = caption.check(cap, content)[:2]
    assert not [w for w in warns if 'E102' in w]


def test_cookie_label_notes():   # E179, cookie r1#16: sulphites, carmine, caramel sweets
    c = {'recipes': [{'name': 'Oat', 'short': 'Oatmeal Raisin', 'base': [], 'sauce': [['Raisins', '112 g', '¾ cup']]},
                     {'name': 'Red', 'short': 'Red Velvet', 'base': [], 'sauce': [['Red food colouring gel', '5 g', '1 tsp']]},
                     {'name': 'Car', 'short': 'Salted Caramel', 'base': [], 'sauce': [['Soft caramel sweets', '150 g', '5¼ oz']]}]}
    line = caption.allergen_line(c)
    assert 'sulphites (Oatmeal Raisin)' in line and 'carmine' in line and 'Caramel sweets can contain soy or gelatin (Salted Caramel)' in line


def test_dressing_rules():   # dressing post: plural dish name, miso soy, croutons gluten, Worcestershire fish
    assert caption.names_dish('Salad dressing: Caesar on romaine', 'Dressings')
    c = {'recipes': [{'name': 'M', 'short': 'Miso', 'base': [['White miso paste', '60 g', '¼ cup']], 'sauce': []},
                     {'name': 'C', 'short': 'Caesar', 'base': [['Worcestershire sauce', '6 g', '1 tsp']],
                      'sauce': [['Croutons', 'to serve', 'to serve']]}]}
    line = caption.allergen_line(c)
    assert 'soy (Miso)' in line and 'gluten (Caesar)' in line and 'fish (Caesar)' in line


def test_honey_and_mayo_notes():   # dressing post
    c = {'recipes': [{'name': 'H', 'short': 'Honey Mustard', 'base': [['Runny honey', '40 g', '2 tbsp'], ['Mayonnaise', '50 g', '¼ cup']], 'sauce': []}]}
    line = caption.allergen_line(c)
    assert 'not suitable for babies under 1' in line and 'mayonnaise often contains mustard' in line


def test_rennet_often_names_and_vinegar_sulphites():   # dressing r1#19
    c = {'recipes': [{'name': 'B', 'short': 'Blue Cheese', 'base': [['Blue cheese, crumbled', '100 g', '¾ cup']], 'sauce': []},
                     {'name': 'G', 'short': 'Greek', 'base': [['Red wine vinegar', '50 g', '3 tbsp']], 'sauce': [['Feta cheese, cubed', 'to serve', 'to serve']]}]}
    line = caption.allergen_line(c)
    assert 'Feta and blue cheese are often made with animal rennet' in line and 'Wine vinegars can contain sulphites (Greek)' in line


def test_mustard_gherkin_sulphites_and_miso_barley():   # dressings r2#9
    c = {'recipes': [{'name': 'H', 'short': 'Honey Mustard', 'base': [['Dijon mustard', '30 g', '2 tbsp']], 'sauce': []},
                     {'name': 'M', 'short': 'Miso', 'base': [['White miso paste', '60 g', '¼ cup']], 'sauce': []}]}
    line = caption.allergen_line(c)
    assert 'sulphites (Honey Mustard)' in line and 'barley, which contains gluten (Miso)' in line


def test_burger_allergen_rules():   # burger post: buns, cheeses, pesto, burger sauce, gochujang
    c = {'recipes': [{'name': 'A', 'short': 'Pesto', 'base': [['Green pesto', '60 g', '¼ cup']], 'sauce': [['Brioche buns, halved', '4', '4']]},
                     {'name': 'B', 'short': 'Korean', 'base': [['Gochujang paste', '38 g', '2 tbsp']],
                      'sauce': [['Cheddar slices', '4', '4'], ['Burger sauce', '60 g', '¼ cup']]}]}
    line = caption.allergen_line(c)
    assert 'gluten (every recipe)' in line and 'eggs (every recipe)' in line and 'milk (every recipe)' in line
    assert 'mustard (Korean)' in line and 'soy (Korean)' in line and 'Pesto contains pine nuts' in line


def test_fried_rice_allergen_rules():   # fried rice post: oyster sauce, kecap manis, char siu, kimchi, chilli oil, curry powder
    c = {'recipes': [{'name': 'S', 'short': 'Special', 'base': [['Oyster sauce', '15 g', '2½ tsp']], 'sauce': [['Char siu pork, diced', '120 g', '4¼ oz']]},
                     {'name': 'N', 'short': 'Nasi Goreng', 'base': [['Kecap manis', '30 g', '1½ tbsp']], 'sauce': []},
                     {'name': 'K', 'short': 'Kimchi', 'base': [['Kimchi, chopped', '150 g', '1 cup']], 'sauce': []},
                     {'name': 'P', 'short': 'Pork', 'base': [['Crispy chilli oil', '30 g', '2½ tbsp'], ['Mild curry powder', '4 g', '2 tsp']], 'sauce': []}]}
    line = caption.allergen_line(c)
    assert 'molluscs (Special)' in line and 'char siu often contains sesame' in line
    assert 'Nasi Goreng' in line.split('soy (')[1] and 'Kimchi often contains fish sauce or shrimp' in line
    assert 'crispy chilli oils contain peanuts or sesame (Pork)' in line and 'Curry powder can contain mustard or celery (Pork)' in line


def test_e191_fried_rice_leftovers_line():   # E191, friedrice r1#3: frying is the rice's one reheat
    import json
    cap = json.load(open('content/friedrice_caption.json')); content = json.load(open('content/friedrice.json'))
    assert not any('E191' in f for f in caption.check(cap, content)[0])
    cap['tips'] = [t for t in cap['tips'] if 'leftover' not in t.lower()]
    assert any('E191' in f for f in caption.check(cap, content)[0])


def test_e197_couscous_is_gluten():   # E197: couscous is durum wheat
    c = {'recipes': [{'name': 'L', 'short': 'Lemon', 'base': [['Couscous', '250 g', '1½ cups']], 'sauce': []}]}
    assert 'gluten (every recipe)' in caption.allergen_line(c)


def test_e201_sulphite_note_names_only_what_is_used():   # E201, couscous r1#20
    c = {'recipes': [{'name': 'J', 'short': 'Jewelled', 'base': [['Dried apricots, chopped', '75 g', '½ cup']], 'sauce': []},
                     {'name': 'H', 'short': 'Halloumi', 'base': [['Halloumi, sliced', '225 g', '8 oz']], 'sauce': []}]}
    line = caption.allergen_line(c)
    assert 'crystallised ginger' not in line and 'Dried fruit can contain sulphites (Jewelled)' in line
    assert 'Halloumi is often made with animal rennet' in line
