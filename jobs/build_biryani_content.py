"""Writes content/biryani.json (D33-D36): 12 biryanis for 4, layered and steamed on the hob. Shared steps are written
once so the same action has the same words on every card (golden rule). US measures: tools/us_measures.py fill."""
import json
from pathlib import Path

PAN = 'In a 24 cm (9 in) lidded pan, '
RICE = 'Boil the rice 5 minutes in 1.5 litres (6 cups) water with the rest of the salt; drain and spread on top.'
STEAM = 'Add the rest of the ghee and the onions; cover tightly; steam on low 20 minutes, rest 10 minutes.'
STEAM_UNTIL = lambda mins, cue: f'Add the rest of the ghee and onions; cover tightly; steam on low {mins} minutes, until {cue}.'
REST = lambda top: f'Rest 10 minutes; fold gently and serve on 4 plates, topped with {top}.'
YOG, PASTE, SPICE = ['Plain yogurt (full-fat)', '150 g', ''], ['Ginger-garlic paste', '30 g', ''], ['Biryani spice mix', '15 g', '']
SALT = ['Fine salt', '18 g', '']
RICE_L, GHEE, ONIONS = ['Basmati rice', '300 g', ''], ['Ghee', '40 g', ''], ['Crispy fried onions', '30 g', '']
TOMS = lambda g: ['Tomatoes, chopped', g, '']


def marinate(what, mins=30):
    return f'Mix the {what} with the yogurt, paste, spice mix and 1 tsp of the salt; chill {mins} minutes.'


def serve(top):
    return f'Fold the layers gently and serve on 4 plates, topped with {top}.'


def card(n, photo, title, short, tagline, base, finish, method, notes, full=None):
    c = {'n': n, 'photo': photo, 'title': list(title), 'short': short, 'tagline': tagline, 'base': base,
         'sauce': [RICE_L, GHEE, ONIONS] + finish, 'sauce_label': 'Rice & finish', 'method': method, 'notes': notes}
    if full:
        c['caption_name'] = full
    return c


R = [
    card('01', '01_chicken.jpg', ('Chicken', 'Biryani'), 'Chicken', 'Tender spiced chicken under fluffy layered rice.',
         [['Chicken thigh chunks', '500 g', ''], ['Green chillies, slit', '2', '2'], YOG, PASTE, SPICE, SALT],
         [['Fresh coriander', 'to finish', 'to finish']],
         [marinate('chicken and chillies'),
          PAN + 'cook the chicken in half the ghee for 12 minutes, until no pink is left.', RICE, STEAM,
          serve('coriander (cilantro) leaves')],
         ['Rinse the rice until the water runs clear so the grains stay separate.',
          'Thigh stays juicier than breast through the long steam.',
          'For saffron colour, drizzle a pinch of saffron in 2 tbsp warm milk over the rice.']),
    card('02', '02_lamb.jpg', ('Lamb', 'Biryani'), 'Lamb', 'Slow-simmered lamb, soft enough to cut with a spoon.',
         [['Lamb shoulder, diced', '500 g', ''], TOMS('200 g'), YOG, PASTE, SPICE, SALT],
         [['Fresh mint leaves', 'to finish', 'to finish']],
         [PAN + 'brown the lamb in half the ghee; stir in the yogurt, paste and spice mix.',
          'Add the tomatoes, 1 tsp of the salt and 250 ml (1 cup) water; cover and simmer 1 hour, until tender.',
          RICE, STEAM, serve('mint leaves')],
         ['Shoulder turns tender in an hour; leaner leg can take longer.',
          'If the sauce is thin after an hour, simmer uncovered until thick.',
          'Full-fat yogurt is less likely to split in the hot pan; stir it in quickly.']),
    card('03', '03_kofta.jpg', ('Kofta', 'Biryani'), 'Kofta', 'Little lamb meatballs and sweet peas in every spoonful.',
         [['Lamb mince', '500 g', ''], ['Frozen peas', '100 g', ''], YOG, PASTE, SPICE, SALT],
         [['Green chillies, sliced', '2', '2']],
         ['Mix the mince, paste and 1 tsp of the salt; roll into 20 small balls.',
          PAN + 'brown the kofta in half the ghee; add the yogurt, peas and spice mix.',
          RICE, STEAM_UNTIL(25, 'no pink is left'), REST('the green chilli slices')],
         ['Wet your hands to roll the kofta so the mince does not stick.',
          'Cut one kofta open: if any pink is left, cover and steam 5 minutes more.',
          'Lamb mince is ground lamb in the US; about 20% fat keeps the kofta juicy.']),
    card('04', '04_prawn.jpg', ('Prawn', 'Biryani'), 'Prawn', 'Juicy king prawns in a light, tangy masala.',
         [['Raw king prawns, peeled', '400 g', ''], TOMS('150 g'), YOG, PASTE, SPICE, SALT],
         [['Lemon, cut into wedges', '1 lemon', '1 lemon']],
         [marinate('prawns', 15),
          PAN + 'cook the tomatoes in half the ghee until soft; stir in the prawns.', RICE,
          STEAM_UNTIL(20, 'prawns are opaque'), REST('a lemon wedge')],
         ['Prawns cook in the steam: frying them first makes them tough.',
          'Frozen king prawns (US: jumbo shrimp) work: thaw them in the fridge.',
          'Squeeze the lemon over at the table for a fresh lift.']),
    card('05', '05_fish.jpg', ('Fish', 'Biryani'), 'Fish', 'Flaky white fish steamed in a bright tomato masala.',
         [['Firm white fish chunks', '500 g', ''], TOMS('150 g'), YOG, PASTE, SPICE, SALT],
         [['Bay leaves', '8', '8']],
         [marinate('fish', 15),
          PAN + 'cook the tomatoes and bay leaves in half the ghee until soft; add the fish.',
          RICE, STEAM_UNTIL(20, 'the fish flakes'), REST('2 of the bay leaves')],
         ['Cut the fish into large chunks so it holds together in the steam.',
          'Cod loin, haddock or hake all work; skin on holds the pieces together.',
          'The bay leaves are for aroma: lift them off before eating.']),
    card('06', '06_egg.jpg', ('Egg', 'Biryani'), 'Egg', 'Boiled eggs in a rich tomato masala, a family favourite.',
         [['Large eggs', '6', '6'], TOMS('200 g'), YOG, PASTE, SPICE, SALT],
         [['Red onion, in rings', '1 small', '1 small']],
         ['Boil the eggs 10 minutes and peel; mix the yogurt, paste, spice mix and 1 tsp of the salt.',
          PAN + 'cook the tomatoes in half the ghee until soft; stir in the yogurt mix and eggs.',
          RICE, STEAM, serve('egg halves and onion rings')],
         ['Prick each peeled egg twice so the masala seeps in.',
          'Use eggs a week old: they peel more cleanly than fresh ones.',
          'Halve the eggs just before serving so the yolks show.']),
    card('07', '07_paneer.jpg', ('Paneer', 'Biryani'), 'Paneer', 'Golden paneer cubes and peas with toasted almonds.',
         [['Paneer, cubed', '400 g', ''], ['Frozen peas', '100 g', ''], YOG, PASTE, SPICE, SALT],
         [['Sliced almonds, toasted', '15 g', '']],
         ['Mix the yogurt, paste, spice mix and 1 tsp of the salt in a bowl.',
          PAN + 'fry the paneer in half the ghee until golden; add the peas and the yogurt mix.', RICE, STEAM,
          serve('the toasted almonds')],
         ['Pat the paneer dry so it fries golden without spitting.',
          'Paneer is set with acid, not rennet, so it suits vegetarians.',
          'Toast the almonds in a dry pan until just golden, 2-3 minutes.']),
    card('08', '08_vegetable.jpg', ('Vegetable', 'Biryani'), 'Vegetable', 'Carrots and peas with crunchy toasted cashews.',
         [['Frozen mixed vegetables', '500 g', ''], YOG, PASTE, SPICE, SALT],
         [['Cashews, toasted', '30 g', '']],
         ['Mix the yogurt, paste, spice mix and 1 tsp of the salt in a bowl.',
          PAN + 'fry the vegetables in half the ghee 5 minutes, until hot; stir in the yogurt mix.', RICE, STEAM,
          serve('the toasted cashews')],
         ['No need to thaw the vegetables; cook off their water before the yogurt.',
          'Fresh carrots, beans and cauliflower work too, cut small.',
          'Toast the cashews in a dry pan until golden, 3-4 minutes.']),
    card('09', '09_mushroom.jpg', ('Mushroom', 'Biryani'), 'Mushroom', 'Meaty mushrooms in a warm, aromatic masala.',
         [['Mushrooms, halved', '500 g', ''], YOG, PASTE, SPICE, SALT],
         [['Spring onion, sliced', '1', '1']],
         ['Mix the yogurt, paste, spice mix and 1 tsp of the salt in a bowl.',
          PAN + 'fry the mushrooms in half the ghee until golden; stir in the yogurt mix.', RICE, STEAM,
          serve('the spring onion')],
         ['Crowded pan? Fry the mushrooms in 2 batches, splitting the ghee.',
          'Chestnut (cremini) or button mushrooms both work.',
          'Use the green part of the spring onion (scallion) for the top.']),
    card('10', '10_chickpea.jpg', ('Chickpea', 'Biryani'), 'Chickpea', 'Hearty spiced chickpeas with jewel-bright pomegranate.',
         [['Chickpeas, drained', '480 g', ''], TOMS('200 g'), YOG, PASTE, SPICE, SALT],
         [['Pomegranate seeds', '30 g', '']],
         ['Mix the yogurt, paste, spice mix and 1 tsp of the salt in a bowl.',
          PAN + 'cook the tomatoes in half the ghee until soft; add the chickpeas and yogurt mix.', RICE, STEAM,
          serve('pomegranate seeds')],
         ['Two standard tins of chickpeas give about 480 g (3 cups) drained.',
          'Rinse the tinned chickpeas well so the masala stays clean-tasting.',
          'Add the pomegranate at the end so the seeds stay cold and crisp.']),
    card('11', '11_kolkata.jpg', ('Kolkata-Style', 'Chicken Biryani'), 'Kolkata',
         'Mild and fragrant, with golden potato and egg.',
         [['Chicken thigh chunks', '500 g', ''], ['Small potatoes, halved', '4', '4'], YOG, PASTE, SPICE, SALT],
         [['Large eggs, hard-boiled', '2', '2']],
         [marinate('chicken and potatoes'),
          PAN + 'cook it all in half the ghee, covered, 20 minutes, until no pink is left.', RICE, STEAM,
          'Fold gently and serve on 4 plates, each topped with half an egg and a potato half.'],
         ['Choose waxy potatoes, and check one is tender before the rice goes on.',
          'Kolkata biryani is mild: use a little less spice mix if you like.',
          'Boil the eggs 10 minutes and halve them just before serving.'], full='Kolkata-Style Chicken'),
    card('12', '12_beef.jpg', ('Beef', 'Biryani'), 'Beef', 'Rich, slow-cooked beef with a fresh chilli kick.',
         [['Beef braising steak, diced', '500 g', ''], TOMS('200 g'), YOG, PASTE, SPICE, SALT],
         [['Red chillies, sliced', '2', '2']],
         [PAN + 'brown the beef in half the ghee; stir in the yogurt, paste and spice mix.',
          'Add the tomatoes, 1 tsp of the salt and 400 ml (1⅔ cups) water; cover; simmer 1½ hours until tender.',
          RICE, STEAM, 'Fold gently and serve on 4 plates, topped with the sliced red chillies.'],
         ['Braising steak (chuck) needs the full 1½ hours to turn tender.',
          'Spice mixes are often salted: taste the curry before its 1 tsp of salt.',
          'Leftovers: chill within an hour, eat within a day, reheat once until steaming hot.']),
]

content = {
    'dish': 'Biryani', 'series': '12 Biryani Variations', 'serves': 'Serves 4', 'photos': 'assets/biryani',
    'cover': {'photo': 'cover.jpg', 'number': '12', 'title': 'Biryani', 'script': 'Variations',
              'subtitle': 'From chicken to Kolkata-style, all on the hob.', 'label': 'Recipe Cards',
              'meta': [{'icon': 'hat', 'main': 'Easy', 'sub': 'Home recipes'},
                       {'icon': 'clock', 'main': '1–2¼ h', 'sub': 'Beef longest'},
                       {'icon': 'cards', 'main': '12 Recipes', 'sub': 'Full recipe cards'}],
              'swipe': 'Swipe for the full recipe cards'},
    'recipes': R,
    'closing': {'heading': 'Which one will you make first?', 'save': 'Save this post for later',
                'follow': 'for more easy recipes, made simple.', 'share': 'Share it with someone who loves biryani.'},
    'accepted_warnings': [],
}
out = Path(__file__).resolve().parents[1] / 'content' / 'biryani.json'
out.write_text(json.dumps(content, ensure_ascii=False, indent=1) + '\n')
print('wrote', out, len(R), 'cards')
