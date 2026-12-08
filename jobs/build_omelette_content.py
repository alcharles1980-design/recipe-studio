"""Writes content/omelette.json (D27-D30). Shared steps are written once so every card uses the same words (golden rule:
the same wording for the same action). US measures come later from tools/us_measures.py fill."""
import json
from pathlib import Path

BEAT = 'Beat the eggs and salt with a fork until no streaks of white remain.'
MELT = 'Melt the butter in a 20 cm (8 in) non-stick pan over a medium-low heat until it foams.'
POUR = 'Pour in the eggs; stir 30 seconds so small soft curds form, then smooth them flat.'
SET_AND_ADD = 'Cook 2 minutes; scatter {f} over one half; cook until just set, with no liquid egg left.'
POUR_SET = 'Pour in the eggs; stir 30 seconds, smooth flat and cook 2–3 minutes until just set, with no liquid egg left.'
MELT_REST = 'Wipe the pan; melt the rest of the butter over a medium-low heat until it foams.'
EGGS, SALT = ['Large eggs', '3', '3'], lambda g: ['Fine salt', g, '']


def butter(g):
    return ['Unsalted butter', g, '']


FULL = {'04': 'Mushroom & Gruyère', '06': 'Smoked Salmon & Dill', '07': 'Tomato, Mozzarella & Basil', '10': "Asparagus & Goat's Cheese"}


def card(n, photo, title, short, tagline, base, fill, method, notes, label='Filling & garnish'):
    extra = {'caption_name': FULL[n]} if n in FULL else {}
    return {**{'n': n, 'photo': photo, 'title': list(title), 'short': short, 'tagline': tagline, 'base': base,
            'sauce': fill, 'sauce_label': label, 'method': method, 'notes': notes}, **extra}


R = [
    card('01', '01_herb.jpg', ('French Herb', 'Omelette'), 'French Herb', 'Soft and buttery, flecked with fresh herbs.',
         [EGGS, butter('10 g'), SALT('1.5 g'), ['Chives, finely chopped', '3 g', ''], ['Parsley, finely chopped', '3 g', ''],
          ['Tarragon, finely chopped', '1 g', '']],
         [['Chives, snipped', 'to finish', 'to finish']],
         ['Beat the eggs, salt, chopped chives, parsley and tarragon with a fork until no streaks of white remain.',
          MELT, POUR, 'Cook 2–3 minutes, without stirring, until just set, with no liquid egg left.',
          'Fold it over, slide onto a plate and top with a pinch of snipped chives.'],
         ['A 20 cm (8 in) pan gives 3 eggs the right thickness to fold.',
          'No tarragon? Use chervil or a little dill instead.',
          'Serve straight away; an omelette keeps cooking in its own heat.'], label='Garnish'),
    card('02', '02_cheddar.jpg', ('Cheddar', 'Omelette'), 'Cheddar', 'Golden cheddar melting in the fold.',
         [EGGS, butter('10 g'), SALT('1.5 g')],
         [['Mature cheddar, grated', '40 g', '']],
         [BEAT, MELT, POUR, SET_AND_ADD.format(f='most of the cheddar'),
          'Fold over the cheese, slide onto a plate and top with the last pinch of cheddar.'],
         ['Cover the pan for the last minute; the steam melts the cheese.',
          'Mature (US: sharp) cheddar gives the most flavour for the least cheese.',
          'Grate the cheddar yourself; it melts more smoothly than ready-grated.']),
    card('03', '03_hamcheese.jpg', ('Ham & Cheese', 'Omelette'), 'Ham & Cheese', 'Ham and melted Emmental in every bite.',
         [EGGS, butter('10 g'), SALT('1.5 g')],
         [['Cooked ham, in strips', '40 g', ''], ['Emmental, grated', '30 g', ''], ['Flat-leaf parsley', 'to finish', 'to finish']],
         [BEAT, MELT, POUR, SET_AND_ADD.format(f='the ham and Emmental'),
          'Fold over the filling, slide onto a plate; top with a parsley sprig.'],
         ['Cut the cooked ham into strips so the omelette folds neatly over it.',
          'Cheddar or Gruyère work too; use the same weight.',
          'Take the ham out of the fridge 10 minutes early so it is not fridge-cold.']),
    card('04', '04_mushroom.jpg', ('Mushroom', '& Gruyère'), 'Mushroom', 'Golden mushrooms and nutty Gruyère.',
         [EGGS, butter('15 g'), SALT('1.5 g')],
         [['Chestnut mushrooms, sliced', '80 g', ''], ['Gruyère, grated', '30 g', ''], ['Fresh thyme', 'to finish', 'to finish']],
         ['In a 20 cm (8 in) non-stick pan, fry the mushrooms in 5 g (1 tsp) butter, 5 minutes, until golden.',
          'Tip onto a plate (keep 3 slices); ' + BEAT[0].lower() + BEAT[1:], MELT_REST, POUR_SET,
          'Add the mushrooms and Gruyère to one half, fold, slide onto a plate; top with the 3 slices and thyme.'],
         ['Fry the mushrooms in one layer, unstirred at first, so they brown.',
          'Any mushrooms work: button, chestnut (cremini) or a wild mix.',
          'Pick a few thyme leaves into the eggs for more flavour.']),
    card('05', '05_spinach.jpg', ('Spinach & Feta', 'Omelette'), 'Spinach & Feta', 'Wilted spinach with salty, creamy feta.',
         [EGGS, butter('15 g'), SALT('1.5 g')],
         [['Baby spinach', '40 g', ''], ['Feta, crumbled', '40 g', '']],
         ['In a 20 cm (8 in) non-stick pan, wilt the spinach in 5 g (1 tsp) butter for 1 minute.',
          'Press the spinach dry on a plate; ' + BEAT[0].lower() + BEAT[1:], MELT_REST, POUR_SET,
          'Add the spinach and most of the feta to one half, fold, slide onto a plate; top with the rest of the feta.'],
         ['Press the spinach well; water left in it makes the omelette soggy.',
          'Baby spinach needs no chopping; it wilts in about a minute.',
          'Crumble the feta by hand into small, even pieces for the top.']),
    card('06', '06_salmon.jpg', ('Smoked Salmon', '& Dill'), 'Smoked Salmon', 'Silky smoked salmon, cream cheese and dill.',
         [EGGS, butter('10 g'), SALT('1.5 g')],
         [['Smoked salmon, in strips', '50 g', ''], ['Cream cheese (full-fat)', '20 g', ''], ['Fresh dill', 'to finish', 'to finish']],
         [BEAT, MELT, POUR, 'Cook 2 minutes; dot cream cheese and salmon over one half; cook until just set, with no liquid egg left.',
          'Fold over the filling, slide onto a plate; top with the kept salmon strip, curled, and the dill.'],
         ['Pregnant? Heat the salmon in the pan until steaming hot first (NHS advice).',
          'Soften the cream cheese for a few minutes so it dots on easily.',
          'Keep back 1 strip of salmon and a dill sprig for the top.']),
    card('07', '07_caprese.jpg', ('Tomato, Mozzarella', '& Basil'), 'Caprese', 'Caprese-style: sweet tomatoes, mozzarella and basil.',
         [EGGS, butter('10 g'), SALT('1.5 g')],
         [['Cherry tomatoes, halved', '4', '4'], ['Mini mozzarella balls', '40 g', ''], ['Fresh basil leaves', '6', '6']],
         [BEAT, MELT, POUR, 'Cook 2 minutes; scatter the filling over one half; cook until just set, with no liquid egg left.',
          'Fold over the filling, slide onto a plate; top with the kept tomato half and basil.'],
         ['Pat the tomatoes dry, cut side down on kitchen paper, before you start.',
          'Pat the mozzarella balls dry so the eggs do not turn watery.',
          'Keep back 1 tomato half and 2 basil leaves for the top.']),
    card('08', '08_masala.jpg', ('Masala', 'Omelette'), 'Masala', 'Indian-style, with onion, tomato, chilli and coriander.',
         [EGGS, ['Ghee or butter', '10 g', ''], SALT('1.5 g'), ['Ground turmeric', '0.75 g', '']],
         [['Red onion, finely chopped', '30 g', ''], ['Tomato, deseeded, chopped', '40 g', ''],
          ['Green chilli, sliced', '1', '1'], ['Fresh coriander, chopped', '3 g', '']],
         ['Beat the eggs, salt and turmeric with a fork until no streaks of white remain.',
          'Stir in the onion, tomato, most of the chilli and most of the coriander (cilantro).',
          'Melt the ghee in a 20 cm (8 in) non-stick pan over a medium-low heat until hot.',
          'Pour in the eggs; stir 30 seconds, then cook 3–4 minutes until just set, with no liquid egg left.',
          'Fold it over, slide onto a plate and top with the last coriander and 2 chilli slices.'],
         ['For a milder omelette, take the seeds out of the chilli.',
          'Prefer the onion sweet? Soften it in the ghee for 2 minutes first.',
          'Serve with buttered toast or a warm chapati.'], label='Mix-ins & garnish'),
    card('09', '09_chorizo.jpg', ('Chorizo & Pepper', 'Omelette'), 'Chorizo & Pepper', 'Smoky chorizo and sweet red pepper.',
         [EGGS, butter('10 g'), SALT('1.5 g')],
         [['Chorizo, thinly sliced', '40 g', ''], ['Red pepper, in strips', '50 g', '']],
         ['In a 20 cm (8 in) non-stick pan, fry the chorizo and pepper for 5 minutes over a medium heat.',
          'Tip onto a plate; ' + BEAT[0].lower() + BEAT[1:],
          'Wipe the pan; melt the butter over a medium-low heat until it foams.', POUR_SET,
          'Add the pepper and all but 2 chorizo slices to one half, fold, slide onto a plate; top with those 2.'],
         ['Wipe out the red chorizo oil so the omelette stays pale yellow.',
          'Use a cured chorizo ring, cut into rounds about 5 mm (¼ in) thick.',
          'Pat the pepper strips dry so they fry rather than steam.']),
    card('10', '10_asparagus.jpg', ('Asparagus &', "Goat's Cheese"), 'Asparagus', "Tender asparagus and creamy goat's cheese.",
         [EGGS, butter('15 g'), SALT('1.5 g')],
         [['Asparagus spears', '4', '4'], ["Goat's cheese (rindless)", '40 g', '']],
         ['In a 20 cm (8 in) non-stick pan, fry the halved spears in 5 g (1 tsp) butter for 4 minutes, until tender.',
          'Tip onto a plate (keep 2 tips); ' + BEAT[0].lower() + BEAT[1:], MELT_REST, POUR_SET,
          "Add the asparagus and most of the cheese to one half, fold, slide onto a plate; top with the rest."],
         ['Snap off the woody ends; the spears break where they turn tender.',
          "Pasteurised, rindless goat's cheese melts best and is safe in pregnancy.",
          "Cross the 2 kept tips on top with a crumb or two of the cheese."]),
    card('11', '11_denver.jpg', ('Denver', 'Omelette'), 'Denver', 'The American diner classic: ham, pepper and cheddar.',
         [EGGS, butter('15 g'), SALT('1.5 g')],
         [['Cooked ham, diced', '30 g', ''], ['Green pepper, diced', '30 g', ''], ['Spring onions, sliced', '2', '2'],
          ['Cheddar, grated', '30 g', '']],
         ['In a 20 cm (8 in) non-stick pan, soften the ham, pepper and spring onion in 5 g (1 tsp) butter.',
          'Tip onto a plate; ' + BEAT[0].lower() + BEAT[1:], MELT_REST, POUR_SET,
          'Add the ham mix and cheddar to one half, fold, slide onto a plate; top with the spring onion greens.'],
         ['Dice the cooked ham and pepper the same small size so they cook evenly.',
          'Use half a red pepper and half a green for more colour.',
          'Keep back the green tops of the spring onions (scallions) for the top.']),
    card('12', '12_bacon.jpg', ('Bacon & Cheddar', 'Omelette'), 'Bacon & Cheddar', 'Crisp bacon and melted cheddar.',
         [EGGS, butter('10 g'), SALT('1.5 g')],
         [['Streaky bacon rashers', '2', '2'], ['Cheddar, grated', '30 g', '']],
         ['In a 20 cm (8 in) non-stick pan, fry the bacon over a medium heat for 6–8 minutes, until crisp.',
          'Drain on kitchen paper and crumble; ' + BEAT[0].lower() + BEAT[1:],
          'Wipe the pan; melt the butter over a medium-low heat until it foams.', POUR_SET,
          'Add the cheddar and most of the bacon to one half, fold, slide onto a plate; top with the rest.'],
         ['Start the bacon in a cold pan so the fat melts out and it crisps.',
          'Streaky (US: regular sliced) bacon crisps best, smoked or not.',
          'Break a little bacon very small for the top so it sits neatly.']),
]

content = {
    'dish': 'Omelette', 'series': '12 Omelette Variations', 'serves': 'Serves 1', 'photos': 'assets/omelette',
    'cover': {'photo': 'cover.jpg', 'number': '12', 'title': 'Omelette', 'script': 'Variations',
              'subtitle': 'From French herb to bacon & cheddar.', 'label': 'Recipe Cards',
              'meta': [{'icon': 'hat', 'main': 'Easy', 'sub': 'Home recipes'},
                       {'icon': 'clock', 'main': '10–15 min', 'sub': 'One pan each'},
                       {'icon': 'cards', 'main': '12 Recipes', 'sub': 'Full recipe cards'}],
              'swipe': 'Swipe for the full recipe cards'},
    'recipes': R,
    'closing': {'heading': 'Which one will you make first?', 'save': 'Save this post for later',
                'follow': 'for more easy recipes, made simple.', 'share': 'Share it with someone who loves breakfast.'},
    'accepted_warnings': [],
}
out = Path(__file__).resolve().parents[1] / 'content' / 'omelette.json'
out.write_text(json.dumps(content, ensure_ascii=False, indent=1) + '\n')
print('wrote', out, len(R), 'cards')
