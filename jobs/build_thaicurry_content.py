"""Writes content/thaicurry.json (D40-D42): 12 Thai curries for 4 with shop-bought paste, served with jasmine rice
(khao soi with egg noodles). Shared steps are written once so the same action has the same words on every card.
US measures: tools/us_measures.py fill."""
import json
from pathlib import Path

RICE = 'Rinse the rice; simmer it, covered, in 480 ml (2 cups) water on low 12 minutes, then rest 10 minutes.'
RICE_LATE = 'Meanwhile, simmer the rinsed rice, covered, in 480 ml (2 cups) water on low 12 minutes; rest 10 minutes.'
PASTE = 'In a large pan, fry the paste in the vegetable oil over a medium heat for 2 minutes, until fragrant.'
SEASON = lambda top: f'Stir in the fish sauce and sugar; serve in 4 bowls with the rice, topped with {top}.'
SEASON_VEG = lambda top: f'Stir in the soy sauce and sugar; serve in 4 bowls with the rice, topped with {top}.'
MILK, FISH, SUGAR = ['Coconut milk (full-fat)', '400 g', ''], ['Fish sauce', '30 g', ''], ['Soft light brown sugar', '9 g', '']
SOY = ['Soy sauce', '30 g', '']
RICE_L, OIL = ['Jasmine rice', '300 g', ''], ['Vegetable oil', '14 g', '']


def paste(kind):
    return [f'Thai {kind} curry paste', '60 g', '']


def card(n, photo, title, short, tagline, base, finish, method, notes, full=None, label='Also needed', lines=None):
    c = {'n': n, 'photo': photo, 'title': list(title), 'short': short, 'tagline': tagline, 'base': base,
         'sauce': (lines or [RICE_L, OIL]) + finish, 'sauce_label': label, 'method': method, 'notes': notes}
    if full:
        c['caption_name'] = full
    return c


R = [
    card('01', '01_greenchicken.jpg', ('Green Chicken', 'Curry'), 'Green Chicken', 'The classic: creamy, fragrant and gently hot.',
         [['Chicken thigh chunks', '500 g', ''], paste('green'), MILK, FISH, SUGAR, ['Green beans, halved', '100 g', '']],
         [['Aubergine, sliced', '150 g', ''], ['Thai basil leaves', 'to finish', 'to finish'], ['Red chilli, sliced', '1', '1']],
         [RICE, 'In a large pan, fry the paste in 3 tbsp of the coconut milk over a medium heat for 2 minutes, until fragrant.',
          'Add the chicken and stir 2 minutes; pour in the rest of the coconut milk and bring to a simmer.',
          'Add the beans and aubergine (eggplant); simmer 10 minutes, until no pink is left in the chicken.',
          SEASON('Thai basil and chilli slices')],
         ['Tear the basil over just before serving so it stays bright green.',
          'Pastes vary: some Thai brands are much hotter, so start with 1 tbsp.',
          'Thigh stays juicier than breast in the simmering sauce.'], lines=[RICE_L]),
    card('02', '02_redbeef.jpg', ('Red Beef', 'Curry'), 'Red Beef', 'Tender strips of steak in a rich red coconut sauce.',
         [['Sirloin steak, sliced', '500 g', ''], paste('red'), MILK, FISH, SUGAR, ['Red pepper, in strips', '150 g', '']],
         [['Fresh coriander', 'to finish', 'to finish']],
         [RICE, PASTE, 'Pour in the coconut milk, add the pepper and simmer 5 minutes, until the pepper (bell pepper) softens.',
          'Add the beef; simmer 3–4 minutes, until it is no longer pink.',
          SEASON('coriander (cilantro) leaves')],
         ['Slice the steak thinly across the grain so it stays tender.',
          'Freeze the steak for 20 minutes first: it slices more thinly.',
          'Add the coriander just before serving so it stays bright.']),
    card('03', '03_massaman.jpg', ('Massaman', 'Beef Curry'), 'Massaman', 'Slow-cooked beef and potatoes with roasted peanuts.',
         [['Beef braising steak, diced', '500 g', ''], paste('massaman'), MILK, FISH, SUGAR, ['Waxy potatoes, in chunks', '400 g', '']],
         [['Roasted peanuts, chopped', '40 g', '']],
         [PASTE, 'Add the beef, coconut milk and 250 ml (1 cup) water; cover and simmer on low 1 hour.',
          'Add the potatoes; simmer uncovered 25 minutes, until the beef and potatoes are tender.',
          RICE_LATE, SEASON('the chopped peanuts')],
         ['Massaman is mild and slightly sweet: the gentlest curry here.',
          'Braising steak (chuck) needs the full time to turn tender.',
          'Toast the peanuts in a dry pan for extra crunch.']),
    card('04', '04_panang.jpg', ('Panang', 'Beef Curry'), 'Panang', 'Thick and rich, with fragrant lime leaves.',
         [['Sirloin steak, sliced', '500 g', ''], paste('panang'), MILK, FISH, SUGAR, ['Makrut lime leaves', '4', '4']],
         [['Thai basil leaves', 'to finish', 'to finish']],
         [RICE, PASTE,
          'Add all but 2 tbsp of the coconut milk and the lime leaves, torn; simmer 5 minutes, until thick.',
          'Add the steak; simmer 3–4 minutes, until it is no longer pink.',
          'Stir in the fish sauce and sugar; serve in 4 bowls with rice, swirled with the kept coconut milk and basil.'],
         ['Panang should be thick: simmer a little longer if it looks thin.',
          'Lime leaves freeze well: keep a bag for next time.',
          'Tear the lime leaves to release their scent; lift them out before eating.']),
    card('05', '05_yellowchicken.jpg', ('Yellow Chicken', 'Curry'), 'Yellow Chicken', 'Mild and golden, with potato and onion.',
         [['Chicken thigh chunks', '500 g', ''], paste('yellow'), MILK, FISH, SUGAR, ['Waxy potatoes, 2 cm cubes', '300 g', '']],
         [['Onion, in wedges', '1 medium', '1 medium'], ['Crispy fried shallots', '15 g', '']],
         [RICE, PASTE, 'Add the chicken, potatoes, onion and coconut milk; bring to a simmer.',
          'Simmer 15 minutes, until the potatoes are tender and no pink is left in the chicken.',
          SEASON('crispy shallots')],
         ['2 cm (¾ in) potato cubes cook in the same time as the chicken.',
          'Yellow curry is the mildest paste after massaman: good for children.',
          'Shop-bought crispy shallots keep for months in the cupboard.']),
    card('06', '06_redduck.jpg', ('Red Duck', 'Curry'), 'Red Duck', 'A Thai restaurant favourite with sweet pineapple.',
         [['Duck breasts', '2', '2'], paste('red'), MILK, FISH, SUGAR, ['Pineapple chunks', '150 g', '']],
         [['Cherry tomatoes', '8', '8'], ['Red grapes', '8', '8'], ['Thai basil sprigs', 'to finish', 'to finish']],
         [RICE, 'Fry the duck, skin side down, in a large pan on a medium heat 6 minutes; slice thinly on a board.',
          'Pour off most of the duck fat; fry the paste in the pan for 2 minutes, until fragrant.',
          'Add the coconut milk, duck, pineapple, tomatoes and grapes; simmer 5 minutes, until no pink is left.',
          SEASON('Thai basil sprigs')],
         ['Score the duck skin first so the fat melts out and the skin crisps.',
          'Plate the duck slices skin side up, on top of the curry.',
          'Lychees (peeled and stoned, or tinned) can replace the grapes.'], lines=[RICE_L]),
    card('07', '07_greenprawn.jpg', ('Green Prawn', 'Curry'), 'Green Prawn', 'Juicy king prawns in a fresh, zingy green curry.',
         [['Raw king prawns, peeled', '400 g', ''], paste('green'), MILK, FISH, SUGAR, ['Green beans, halved', '150 g', '']],
         [['Lime, cut into wedges', '1 lime', '1 lime']],
         [RICE, PASTE, 'Pour in the coconut milk, add the beans and simmer 5 minutes.',
          'Add the prawns; simmer 3 minutes, until pink and opaque.',
          SEASON('a lime wedge')],
         ['Prawns toughen fast: take the pan off the heat once pink and opaque.',
          'Frozen king prawns (US: jumbo shrimp) work: thaw them in the fridge.',
          'Squeeze the lime over at the table for a fresh, sour lift.']),
    card('08', '08_redprawn.jpg', ('Red Prawn', '& Pineapple'), 'Red Prawn', 'Sweet, sour and hot, and quick to make.',
         [['Raw whole king prawns', '600 g', ''], paste('red'), MILK, FISH, SUGAR, ['Pineapple chunks', '200 g', '']],
         [['Red chilli, sliced', '1', '1'], ['Fresh coriander', 'to finish', 'to finish']],
         [RICE, PASTE, 'Pour in the coconut milk, add the pineapple and simmer 5 minutes.',
          'Add the prawns; simmer 3 minutes, until pink and opaque.',
          SEASON('chilli and coriander (cilantro)')],
         ['Taste before serving: the pineapple adds sweetness, so you may need less sugar.',
          'Fresh pineapple is brighter; tinned is fine, drained.',
          'Whole prawns (shrimp) stay juicy; peel at the table, or use 340 g (12 oz) peeled.']),
    card('09', '09_jungle.jpg', ('Jungle', 'Pork Curry'), 'Jungle Pork', 'Fiery and brothy, made without coconut milk.',
         [['Pork fillet, thinly sliced', '500 g', ''], paste('red'), ['Chicken stock', '500 g', ''], FISH,
          ['Green beans, halved', '100 g', ''], ['Baby corn, halved', '100 g', '']],
         [['Bamboo shoots, drained', '100 g', ''], ['Green peppercorns (jar)', 'to finish', 'to finish']],
         [RICE, PASTE, 'Add the stock, beans, baby corn and bamboo shoots; simmer 5 minutes.',
          'Add the pork; simmer 5 minutes, until no pink is left.',
          'Stir in the fish sauce; serve in 4 bowls with the rice, topped with green peppercorns.'],
         ['Jungle curry is hot and has no coconut: add more stock to tame it.',
          'Rinse the jarred green peppercorns, then scatter them over just before serving.',
          'Slice the pork fillet (US: tenderloin) thinly so it cooks quickly.']),
    card('10', '10_pumpkin.jpg', ('Red Pumpkin', 'Curry'), 'Red Pumpkin', 'Sweet, velvety pumpkin in a warming red curry.',
         [['Pumpkin, in chunks', '600 g', ''], ['Vegan red curry paste', '60 g', ''], MILK, SOY, SUGAR],
         [['Pumpkin seeds, toasted', '15 g', '']],
         [RICE, PASTE, 'Add the pumpkin and coconut milk; bring to a simmer.',
          'Simmer 15 minutes, until the pumpkin is tender.',
          SEASON_VEG('toasted pumpkin seeds')],
         ['Cut the pumpkin into even chunks so they soften at the same time.',
          'Butternut squash works the same way.',
          'Toast the pumpkin seeds in a dry pan until they pop.']),
    card('11', '11_greentofu.jpg', ('Green Tofu', '& Veg Curry'), 'Green Tofu & Veg', 'Golden tofu and tender vegetables, all plant-based.',
         [['Firm tofu, cubed', '400 g', ''], ['Vegan green curry paste', '60 g', ''], MILK, SOY, SUGAR, ['Broccoli florets', '200 g', '']],
         [['Baby corn, halved', '100 g', ''], ['Spring onions, sliced', '2', '2']],
         [RICE, 'In a large pan, fry the tofu in the vegetable oil on medium-high 4 minutes until golden; lift onto a plate.',
          'Fry the paste in the same pan over a medium heat for 2 minutes, until fragrant.',
          'Add the coconut milk, tofu, broccoli and baby corn; simmer 5 minutes, until just tender.',
          SEASON_VEG('spring onion')],
         ['Press the tofu between kitchen paper for 10 minutes so it fries golden.',
          'Many green pastes contain shrimp: check the label says vegan.',
          'Use the green part of the spring onion (scallion) for the top.'], lines=[RICE_L, ['Vegetable oil', '28 g', '']]),
    card('12', '12_khaosoi.jpg', ('Khao Soi', 'Chicken Noodles'), 'Khao Soi', 'Northern Thai curry noodle soup with crispy noodles.',
         [['Chicken drumsticks', '4', '4'], paste('red'), MILK, ['Chicken stock', '500 g', ''], FISH, SUGAR],
         [['Lime, sliced', '1 lime', '1 lime']], label='Also needed',
         lines=[['Dried egg noodles', '250 g', ''], ['Vegetable oil', '54 g', '']],
         method=['In a large pan, fry the paste in 1 tbsp of the vegetable oil over a medium heat for 2 minutes, until fragrant.',
                 'Add the drumsticks, coconut milk and stock; cover and simmer 35 minutes, until no pink is left.',
                 'Cook the noodles as the packet says; drain well, and pat a quarter of them dry on kitchen paper.',
                 'Fry the dry quarter in the rest of the oil on a medium-high heat until crisp (it spits); drain on paper.',
                 'Stir in the fish sauce and sugar; serve over the noodles in 4 bowls, topped with crispy noodles and lime.'],
         notes=['Check the drumsticks near the bone: no pink should be left.',
                'Some cooks add 1 tsp curry powder with the paste for a warmer flavour.',
                'Pickled mustard greens or shallots on the side are traditional.']),
]

content = {
    'dish': 'Thai Curry', 'series': '12 Thai Curries', 'serves': 'Serves 4', 'photos': 'assets/thaicurry',
    'cover': {'photo': 'cover.jpg', 'number': '12', 'title': 'Thai Curries', 'script': 'Made Easy',
              'subtitle': 'Green chicken to khao soi, with shop-bought paste.', 'label': 'Recipe Cards',
              'meta': [{'icon': 'hat', 'main': 'Easy', 'sub': 'Home recipes'},
                       {'icon': 'clock', 'main': '25 min–1½ h', 'sub': 'Massaman longest'},
                       {'icon': 'cards', 'main': '12 Recipes', 'sub': 'Full recipe cards'}],
              'swipe': 'Swipe for the full recipe cards'},
    'recipes': R,
    'closing': {'heading': 'Which one will you make first?', 'save': 'Save this post for later',
                'follow': 'for more easy recipes, made simple.', 'share': 'Share it with someone who loves Thai food.'},
    'accepted_warnings': [],
}
out = Path(__file__).resolve().parents[1] / 'content' / 'thaicurry.json'
out.write_text(json.dumps(content, ensure_ascii=False, indent=1) + '\n')
print('wrote', out, len(R), 'cards')
