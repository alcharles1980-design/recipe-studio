"""Writes content/burgers.json (D54-D57): 15 burgers, each makes 4, as open burgers in the photos. Meat and fish patties
are cooked right through (UK FSA: steaming hot, no pink in the centre, juices clear). Shared steps are written once.
US measures: tools/us_measures.py fill."""
import json
from pathlib import Path

SHAPE = lambda what='the beef': f'Divide {what} into 4; shape each into a patty 2 cm (¾ in) thick, a little wider than the bun.'
DIP = 'Press a shallow dip in the middle of each with your thumb so they stay flat; chill 20 minutes.'
FRY_BEEF = lambda mins='6': f'Season with the salt and pepper; fry in a hot dry pan {mins} minutes a side, until no pink is left.'
FRY_OIL = lambda mins='6', what='patties': (f'Fry the {what} in the vegetable oil over a medium heat {mins} minutes a side, until '
                                           f'no pink is left.')
BUILD = lambda top: f'Toast the buns cut side down 1 minute; top the patties with {top}.'
BUNS = ['Brioche buns, halved', '4', '4']
BEEF = ['Beef mince (15–20% fat)', '600 g', '']
SALT = ['Fine sea salt', '3 g', '']
PEPPER = ['Ground black pepper', 'to finish', 'to finish']
OIL = ['Vegetable oil', '14 g', '']
CRUMBS = ['Fresh breadcrumbs', '45 g', '']
GARLIC = ['Garlic clove, crushed', '1', '1']
MAYO = lambda g: ['Shop-bought mayonnaise', f'{g} g', '']
CHECK = 'Cut into one patty to check: it should be steaming hot all through with no pink.'


def card(n, photo, title, short, tagline, base, build, method, notes):
    return {'n': n, 'photo': photo, 'title': list(title), 'short': short, 'tagline': tagline, 'base': base,
            'sauce': build, 'sauce_label': 'To build', 'method': method, 'notes': notes}


R = [
    card('01', '01_cheeseburger.jpg', ('Classic', 'Cheeseburger'), 'Cheeseburger', 'Juicy beef, melted cheddar and tangy pickles.',
         [BEEF, SALT, PEPPER],
         [BUNS, ['Cheddar slices', '4', '4'], ['Dill pickles, sliced', 'to serve', 'to serve'], ['Burger sauce', '60 g', '']],
         [SHAPE(), DIP, FRY_BEEF(), 'Lay a cheddar slice on each for the last minute, with a lid on, so it melts.',
          BUILD('burger sauce and pickles')],
         [CHECK, 'Handle the mince lightly: pressing hard makes dense, tough burgers.',
          'No burger sauce? Mix 3 tbsp shop-bought mayo, 1 tbsp ketchup and chopped pickle.']),
    card('02', '02_bacon.jpg', ('Bacon', 'Cheeseburger'), 'Bacon Cheeseburger', 'Beef, cheddar and crispy smoked bacon.',
         [BEEF, SALT, PEPPER],
         [BUNS, ['Cheddar slices', '4', '4'], ['Smoked streaky bacon', '8', '8']],
         ['Fry the bacon in a frying pan over a medium heat 8 minutes, turning, until crisp; lift out.', SHAPE(), DIP,
          'Season with salt and pepper; fry in the bacon fat on medium-high 6 minutes a side, until no pink is left.',
          'Melt the cheddar on the patties, lid on, 1 minute; toast the buns; top with 2 rashers of bacon.'],
         ['Streaky bacon (US: bacon) crisps better than back bacon.',
          'Put a lid on for the last minute so the cheddar melts evenly.',
          'Rest the patties 2 minutes before building so the buns stay crisp.']),
    card('03', '03_bluecheese.jpg', ('Blue Cheese', 'Stuffed Beef'), 'Blue Cheese Beef', 'A molten blue cheese middle with sweet onions.',
         [BEEF, ['Blue cheese, crumbled', '68 g', ''], SALT, PEPPER],
         [BUNS, ['Red onions, thinly sliced', '2', '2'], ['Olive oil', '14 g', ''], ['Rocket leaves', 'to serve', 'to serve']],
         ['Cook the onions in the olive oil over a low heat 15 minutes, stirring, until soft and dark.',
          'Divide the beef into 8; flatten each into a thin round about 10 cm (4 in) across.',
          'Put the blue cheese on 4 rounds; cover with the others and pinch to seal into 4 patties.',
          FRY_BEEF('7'), BUILD('onions and rocket (arugula)')],
         ['Seal the edges well so the cheese stays inside as it melts.',
          'The cheese inside is very hot: let them rest 2 minutes before eating.',
          'Stilton or any crumbly blue cheese works.']),
    card('04', '04_lambfeta.jpg', ('Lamb', '& Feta'), 'Lamb & Feta', 'Minty lamb with salty feta and crisp cucumber.',
         [['Lamb mince', '600 g', ''], ['Fresh mint, chopped', '8 g', ''], GARLIC, SALT, PEPPER],
         [BUNS, ['Feta cheese, crumbled', '100 g', ''], ['Red onion, thinly sliced', '½', '½'], ['Cucumber, sliced', 'to serve', 'to serve']],
         ['Mix the lamb with the mint, garlic, salt and pepper using your hands.', SHAPE('the mix'), DIP,
          'Fry in a hot dry frying pan 6 minutes a side, until no pink is left in the centre.',
          BUILD('feta, red onion and cucumber')],
         ['Lamb mince is fatty: pour off some fat before turning the patties if it smokes.',
          'Crumble the feta with your fingers into small pieces.', 'Add a little chopped dill with the mint for a fresher taste.']),
    card('05', '05_kofta.jpg', ('Spiced Lamb', 'Kofta'), 'Lamb Kofta', 'Warm spices, cool yogurt and jewel-bright pomegranate.',
         [['Lamb mince', '600 g', ''], ['Ground cumin', '4 g', ''], ['Ground coriander', '4 g', ''],
          ['Flat-leaf parsley, chopped', '15 g', ''], GARLIC, SALT],
         [BUNS, ['Greek yogurt', '120 g', ''], ['Little gem, shredded', 'to serve', 'to serve'], ['Pomegranate seeds', 'to serve', 'to serve']],
         ['Mix the lamb with the cumin, coriander, parsley, garlic and salt using your hands.', SHAPE('the mix'), DIP,
          'Fry in a hot dry frying pan 6 minutes a side, until no pink is left in the centre.',
          BUILD('yogurt, little gem and pomegranate')],
         ['Toast the ground spices in a dry pan 1 minute first for more flavour.',
          'Keep a pinch of the salt back to stir into the yogurt.', 'Serve extra pomegranate seeds on the side.']),
    card('06', '06_chickenpesto.jpg', ('Chicken', 'Pesto'), 'Chicken Pesto', 'Herby chicken with pesto, mozzarella and tomato.',
         [['Chicken mince', '500 g', ''], ['Green pesto', '60 g', ''], CRUMBS, SALT, OIL],
         [BUNS, ['Mozzarella, sliced', '125 g', ''], ['Tomatoes, sliced', '2', '2']],
         ['Mix the chicken with half the pesto, the breadcrumbs and salt.', SHAPE('the mix'), DIP,
          'Fry in the vegetable oil on a medium heat 6 minutes a side until no pink is left; melt the mozzarella on.',
          BUILD('the rest of the pesto and tomatoes')],
         ['Chicken must be white all through, with no pink, before serving.', 'Wet your hands to shape the chicken: it is sticky.',
          'Put a lid on for the last minute so the mozzarella softens.']),
    card('07', '07_buffalo.jpg', ('Buffalo', 'Chicken'), 'Buffalo Chicken', 'Hot, tangy chicken with cool celery slaw.',
         [['Chicken mince', '500 g', ''], CRUMBS, SALT, OIL, ['Buffalo hot sauce', '60 g', '']],
         [BUNS, ['Celery sticks, sliced', '2', '2'], MAYO(28), ['Blue cheese, crumbled', '30 g', '']],
         ['Mix the chicken with the breadcrumbs and salt.', SHAPE('the mix'), FRY_OIL(),
          'Brush the hot sauce over the patties for the last minute; mix the finely sliced celery with the mayonnaise.',
          BUILD('celery slaw and blue cheese')],
         ['Wash your hands after shaping raw chicken, before touching the buns.', 'Buffalo sauce is hot: start with half and taste.',
          'Slice the celery very thinly so the slaw stays crunchy but soft.']),
    card('08', '08_turkey.jpg', ('Turkey', '& Cranberry'), 'Turkey & Cranberry', 'Christmas in a bun: sage, cranberry and brie.',
         [['Turkey mince', '500 g', ''], ['Fresh sage, chopped', '5 g', ''], CRUMBS, SALT, OIL],
         [BUNS, ['Cranberry sauce', '70 g', ''], ['Brie, sliced', '120 g', '']],
         ['Mix the turkey with the sage, breadcrumbs and salt.', SHAPE('the mix'), DIP,
          'Fry in the vegetable oil on a medium heat 6 minutes a side until no pink is left; melt the brie on.',
          BUILD('cranberry sauce')],
         ['Turkey mince is lean: the breadcrumbs keep it juicy.',
          'Put a lid on for the last minute so the brie melts.', 'Leftover cranberry sauce from a roast dinner works well.']),
    card('09', '09_porkapple.jpg', ('Pork', '& Apple'), 'Pork & Apple', 'Sweet apple, sage and a mustardy mayo.',
         [['Pork mince', '500 g', ''], ['Eating apple, grated', '1', '1'], ['Fresh sage, chopped', '5 g', ''], ['Fresh breadcrumbs', '34 g', ''],
          SALT, OIL],
         [BUNS, ['Green apple, thinly sliced', '1', '1'], ['Wholegrain mustard', '15 g', ''], MAYO(41)],
         ['Squeeze the grated apple to remove its juice; mix with the pork, sage, breadcrumbs and salt.', SHAPE('the mix'),
          FRY_OIL(), 'Stir the mustard into the mayonnaise.', BUILD('mustard mayonnaise and apple slices')],
         ['Pork must be white in the middle, not pink, before serving.', 'Squeezing the apple dry stops the patties falling apart.',
          'Slice the green apple just before serving so it stays pale.']),
    card('10', '10_korean.jpg', ('Korean BBQ', 'Pork'), 'Korean BBQ Pork', 'Sticky, spicy-sweet gochujang glaze and crunch.',
         [['Pork mince', '500 g', ''], ['Fresh ginger, grated', '6 g', ''], GARLIC, ['Soy sauce', '30 g', ''],
          ['Spring onions, sliced', '2', '2'], OIL],
         [BUNS, ['Gochujang paste', '38 g', ''], ['Beansprouts (ready to eat)', 'to serve', 'to serve'], ['Sesame seeds', 'to serve', 'to serve']],
         ['Mix the pork with the ginger, garlic, half the soy sauce and most of the spring onions (scallions).', SHAPE('the mix'),
          FRY_OIL(), 'Mix the gochujang with the rest of the soy sauce; brush over the patties for the last minute.',
          BUILD('beansprouts, spring onion and sesame')],
         ['Wash your hands after shaping raw pork, before touching the buns.', 'Gochujang is a Korean chilli paste, sold in tubs in most supermarkets.',
          'Use beansprouts labelled ready to eat, or stir-fry them until steaming hot.']),
    card('11', '11_mushroomswiss.jpg', ('Mushroom', '& Swiss'), 'Mushroom & Swiss', 'Buttery thyme mushrooms and melting Swiss cheese.',
         [BEEF, SALT, PEPPER, ['Fresh thyme sprigs', '2', '2']],
         [BUNS, ['Chestnut mushrooms, sliced', '250 g', ''], ['Butter', '14 g', ''], ['Swiss cheese slices', '4', '4']],
         ['Fry the mushrooms and thyme leaves in the butter on a medium-high heat 6 minutes, until golden.',
          SHAPE(), DIP, FRY_BEEF(), 'Melt the Swiss cheese on the patties, lid on, 1 minute; toast the buns; top with the mushrooms.'],
         ['Give the mushrooms room in the pan so they brown rather than stew.',
          'Emmental or Gruyère are classic Swiss cheeses that melt well.',
          'Chestnut mushrooms are cremini in the US.']),
    card('12', '12_surfturf.jpg', ('Surf', '& Turf'), 'Surf & Turf', 'Thai-spiced beef topped with sweet chilli prawns.',
         [BEEF, ['Thai red curry paste', '15 g', ''], ['Fresh coriander, chopped', '8 g', ''], SALT],
         [BUNS, ['Raw king prawns, peeled', '12', '12'], ['Sweet chilli sauce', '40 g', ''], ['Carrot & cucumber sticks', 'to serve', 'to serve']],
         ['Mix the beef with the curry paste, most of the coriander (cilantro) and salt.', SHAPE('the mix'), DIP,
          'Fry in a hot dry pan 6 minutes a side, until no pink is left; add the prawns for the last 3 minutes.',
          'Toast the buns 1 minute; top with the prawns, sweet chilli and carrot & cucumber sticks.'],
         ['The prawns (shrimp) are done when pink and opaque all the way through.',
          'Frozen raw prawns work: thaw them in the fridge and cook them through.', 'Thai red curry paste varies in heat: start with less.']),
    card('13', '13_blackbean.jpg', ('Black Bean', '& Chipotle'), 'Black Bean', 'Smoky, hearty and meat-free.',
         [['Black beans, drained', '480 g', ''], ['Tinned sweetcorn, drained', '110 g', ''], ['Chipotle paste', '16 g', ''],
          ['Fresh breadcrumbs', '60 g', ''], SALT, OIL],
         [BUNS, ['Ripe avocados, sliced', '2', '2'], MAYO(55), ['Red onion, in rings', '½', '½']],
         ['Mash the drained black beans roughly with a fork.',
          'Mix in the sweetcorn, half the chipotle paste, the breadcrumbs and salt; shape into 4 patties.', 'Chill 30 minutes so they hold together.',
          'Fry in the vegetable oil over a medium heat 4 minutes a side, until crisp and hot all the way through.',
          'Mix the rest of the chipotle into the mayonnaise; toast the buns; top the patties with it, avocado, onion.'],
         ['Two standard tins of beans give about 480 g (2¾ cups) drained.',
          'Chipotle paste is smoky and hot: add a little at a time.',
          'Slice the avocado just before serving so it stays green.']),
    card('14', '14_beefhalloumi.jpg', ('Beef', '& Halloumi'), 'Beef & Halloumi', 'Garlicky beef with squeaky griddled halloumi.',
         [BEEF, ['Dried oregano', '2 g', ''], GARLIC, SALT],
         [BUNS, ['Halloumi, in 4 slices', '225 g', ''], ['Roasted red peppers (jar)', 'to serve', 'to serve'], ['Rocket leaves', 'to serve', 'to serve']],
         ['Mix the beef with the oregano, garlic and salt.', SHAPE('the mix'), DIP,
          'Fry in a hot dry pan 6 minutes a side, until no pink is left; griddle the halloumi 2 minutes a side.',
          BUILD('halloumi, red pepper and rocket (arugula)')],
         ['Griddle the halloumi only when the burgers are cooked through.', 'Pat the halloumi dry so it browns instead of steaming.',
          'Serve straight away: halloumi turns rubbery as it cools.']),
    card('15', '15_falafel.jpg', ('Chickpea', 'Falafel'), 'Falafel', 'Crisp, herby falafel with creamy tahini.',
         [['Tinned chickpeas, drained', '480 g', ''], ['Flat-leaf parsley, chopped', '20 g', ''], ['Ground cumin', '4 g', ''],
          ['Plain (all-purpose) flour', '30 g', ''], SALT, ['Vegetable oil', '28 g', '']],
         [BUNS, ['Tahini', '45 g', ''], ['Little gem, shredded', 'to serve', 'to serve'], ['Tomatoes, sliced', '2', '2']],
         ['Pulse the chickpeas, parsley, cumin, flour and salt in a food processor until coarse, not smooth.',
          SHAPE('the mix'), 'Chill 30 minutes so they hold together.',
          'Fry in the vegetable oil over a medium heat 4 minutes a side, until crisp, golden and hot all through.',
          'Whisk the tahini with 3 tbsp water until creamy; build with little gem, tomatoes and tahini.'],
         ['Pat the chickpeas dry with kitchen paper so the falafel crisp up.',
          'Tahini thickens as you whisk, then loosens: keep going.',
          'Shape them with wet hands so the mix does not stick.']),
]

content = {
    'dish': 'Burgers', 'series': '15 Burger Creations', 'serves': 'Makes 4', 'photos': 'assets/burgers',
    'cover': {'photo': 'cover.jpg', 'number': '15', 'title': 'Burger Creations', 'script': 'Made Easy',
              'subtitle': 'Beef, lamb, pork, poultry, prawns and veggie.', 'label': 'Recipe Cards',
              'meta': [{'icon': 'hat', 'main': 'Easy', 'sub': 'Shape, chill, fry'},
                       {'icon': 'clock', 'main': '25–50 min', 'sub': 'With chilling'},
                       {'icon': 'cards', 'main': '15 Recipes', 'sub': 'Full recipe cards'}],
              'swipe': 'Swipe for the full recipe cards'},
    'recipes': R,
    'closing': {'heading': 'Which one will you build first?', 'save': 'Save this post for later',
                'follow': 'for more easy recipes, made simple.', 'share': 'Share it with someone who loves a good burger.'},
    'accepted_warnings': [],
}
out = Path(__file__).resolve().parents[1] / 'content' / 'burgers.json'
out.write_text(json.dumps(content, ensure_ascii=False, indent=1) + '\n')
print('wrote', out, len(R), 'cards')
