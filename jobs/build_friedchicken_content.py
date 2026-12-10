"""Writes content/friedchicken.json (D71-D76): 11 fried chicken recipes with dips, each serves 4, shown as a pile of
pieces on the gold-rim plate with a small dip bowl. Bone-in thighs and drumsticks on cards 01, 02, 03, 05, 07, 10, 11
(D76: the photos show bones), boneless thigh on 06, 08, 09, wings on 04. Deep-fried in a 3-litre pan no more than a
third full, on a thermometer, in batches; bone-in to 75 C at the bone. An air-fryer tip on each card (D73).
US measures: tools/us_measures.py fill."""
import json
from pathlib import Path

BONE = ['Bone-in chicken pieces', '1200 g', '']
CHK = ['Boneless chicken thighs', '700 g', '']
OILF = ['Vegetable oil, for frying', '1000 ml', '']
BUTTERMILK = ['Buttermilk', '250 g', '']
FLOUR = lambda g=150: ['Plain (all-purpose) flour', f'{g} g', '']
SALT = lambda g=6: ['Fine sea salt', f'{g} g', '']
EGGS = ['Large eggs, beaten', '2', '2']
MAYO = lambda g=100: ['Mayonnaise', f'{g} g', '']
HEAT = lambda c=160, f=325: f'Heat the vegetable oil in a deep 3-litre pan, a third full at most, to {c} °C ({f} °F) on a thermometer.'
FRY_B = lambda m=14: f'Fry in batches {m} minutes, turning, until golden with no pink and 75 °C (165 °F) at the bone; drain.'
FRY_S = lambda m=5: f'Fry in batches {m} minutes, turning, until golden with no pink; drain.'
PLATE = lambda top: f'Plate for 4 people with the dip; top with {top}.'


def card(n, photo, title, short, tagline, base, dip, method, notes):
    return {'n': n, 'photo': photo, 'title': list(title), 'short': short, 'tagline': tagline, 'base': base,
            'sauce': dip, 'sauce_label': 'Dip & garnish', 'method': method, 'notes': notes}


R = [
    card('01', '01_southern.jpg', ('Southern', 'Fried Chicken'), 'Southern', 'Craggy buttermilk crust with sweet honey mustard.',
         [BONE, BUTTERMILK, FLOUR(), ['Paprika', '4 g', ''], SALT(), OILF],
         [MAYO(), ['Dijon mustard', '30 g', ''], ['Honey', '30 g', ''], ['Thyme sprigs', '2', '2']],
         ['Soak the chicken in the buttermilk with half the salt, 30 minutes, chilled.',
          'Mix the flour, paprika and the rest of the salt; press each piece into it to coat.',
          HEAT(),
          FRY_B(),
          'Mix the mayonnaise, mustard and honey for the dip. ' + PLATE('the thyme')],
         ['Ask the butcher to chop 8 thighs and drumsticks in half, through the bone.',
          'Never leave hot oil unattended, and let it cool fully before you move it.',
          'Air fryer: spray; 200 °C (400 °F) 25 minutes, turning, to 75 °C (165 °F).']),
    card('02', '02_korean.jpg', ('Korean', 'Fried Chicken'), 'Korean', 'Sticky sweet-spicy glaze with a creamy chilli dip.',
         [BONE, ['Cornflour', '100 g', ''], ['Light soy sauce', '15 g', ''], SALT(3),
          ['Spring onions (scallions)', '2', '2'], OILF],
         [['Gochujang', '50 g', ''], ['Honey', '30 g', ''], MAYO(), ['Sesame seeds', 'to finish', 'to finish']],
         ['Toss the chicken with the soy sauce and salt, then the cornflour (cornstarch), until coated.',
          HEAT(),
          FRY_B(),
          'Warm most of the gochujang with the honey in a small pan on low 1 minute; toss the chicken in it.',
          'Mix the last gochujang into the mayonnaise. Plate for 4 people; top with sesame and spring onions.'],
         ['Gochujang is a Korean chilli paste; find it in larger supermarkets.',
          'Glaze just before serving so the crust stays crisp.',
          'Air-fry 25 minutes at 200 °C (400 °F) to 75 °C (165 °F), then glaze.']),
    card('03', '03_nashville.jpg', ('Nashville', 'Hot Chicken'), 'Nashville Hot', 'Fiery cayenne heat cooled with creamy ranch.',
         [BONE, BUTTERMILK, FLOUR(), ['Cayenne pepper', '5 g', ''], SALT(), OILF],
         [['Sour cream', '120 g', ''], MAYO(57), ['Flat-leaf parsley, chopped', '5 g', ''], ['Dill pickle slices', '3', '3']],
         ['Soak the chicken in the buttermilk with half the salt, 30 minutes, chilled.',
          'Mix the flour, half the cayenne and the rest of the salt; press each piece into it to coat.',
          HEAT(),
          FRY_B(),
          'Brush with 60 ml (¼ cup) hot oil whisked with the last cayenne. Plate for 4 people; top with pickles.'],
         ['Ladle the hot oil carefully into a heatproof bowl before adding the cayenne.',
          'For the ranch, mix the sour cream, mayonnaise and parsley; chill until needed.',
          'Air-fry 25 minutes at 200 °C (400 °F) to 75 °C (165 °F); brush with cayenne oil.']),
    card('04', '04_buffalo.jpg', ('Buffalo', 'Wings'), 'Buffalo Wings', 'Tangy hot-sauce wings with a cool blue cheese dip.',
         [['Chicken wings, jointed', '1000 g', ''], ['Cornflour', '36 g', ''], SALT(5), ['Hot sauce', '100 g', ''],
          ['Butter', '40 g', ''], OILF],
         [['Blue cheese, crumbled', '75 g', ''], ['Sour cream', '100 g', ''], MAYO(57), ['Celery sticks', '3', '3']],
         ['Pat the wings dry; toss with the salt and cornflour (cornstarch).',
          HEAT(170, 340),
          'Fry in batches 10 minutes, turning, until golden with no pink and 75 °C (165 °F) at the bone; drain.',
          'Melt the butter into the hot sauce in a small pan on low; toss the wings in it.',
          'Mash the blue cheese into the sour cream and mayonnaise. Plate for 4 people with the dip and celery.'],
         ['Joint the wings at the joints and discard the tips, or buy them ready jointed.',
          'Use a vinegar-based hot sauce such as Louisiana style.',
          'Air fryer: spray the wings; 200 °C (400 °F) 22 minutes, turning, to 75 °C (165 °F).']),
    card('05', '05_karaage.jpg', ('Japanese', 'Karaage'), 'Karaage', 'Light, crisp, juicy chicken with zesty lemon mayo.',
         [BONE, ['Light soy sauce', '30 g', ''], ['Fresh ginger, grated', '10 g', ''], ['Garlic cloves, crushed', '2', '2'],
          ['Potato starch', '100 g', ''], OILF],
         [MAYO(), ['Lemon juice', '10 g', ''], ['Lemon wedge', '1', '1']],
         ['Mix the chicken with the soy sauce, ginger and garlic; chill 30 minutes.',
          'Toss the pieces in the potato starch until coated and dry-looking.',
          HEAT(),
          FRY_B(),
          'Mix the mayonnaise and lemon juice for the dip. Plate for 4 people with the dip and the lemon wedge.'],
         ['Potato starch gives the lightest crust; cornflour (cornstarch) works too.',
          'Shake off loose starch before frying so the oil stays clean.',
          'Air fryer: spray well; 200 °C (400 °F) 25 minutes, shaking, to 75 °C (165 °F).']),
    card('06', '06_cajun.jpg', ('Cajun', 'Popcorn Chicken'), 'Cajun Popcorn', 'Spicy crunchy bites with a tangy remoulade.',
         [CHK, BUTTERMILK, FLOUR(120), ['Cajun seasoning', '10 g', ''], SALT(3), OILF],
         [MAYO(), ['Capers, chopped', '9 g', ''], ['Dijon mustard', '10 g', ''], ['Flat-leaf parsley, chopped', 'to finish', 'to finish']],
         ['Cut the chicken into 3 cm (1¼ in) bites; soak in the buttermilk and half the salt 30 minutes, chilled.',
          'Mix the flour, most of the Cajun seasoning and the rest of the salt; toss the bites in it.',
          HEAT(170, 340),
          FRY_S(4),
          'Mix the mayonnaise, capers, mustard and last Cajun. ' + PLATE('parsley')],
         ['Toss the bites in the flour in a bag for an even coat with less mess.',
          'Cajun seasoning is often salty; taste a bite before adding more salt.',
          'Air fryer: spray the bites; 200 °C (400 °F) 12 minutes, shaking, until no pink.']),
    card('07', '07_garlicherb.jpg', ('Garlic', '& Herb'), 'Garlic & Herb', 'Golden herby crust with a punchy garlic aioli.',
         [BONE, BUTTERMILK, FLOUR(), ['Garlic granules', '4 g', ''], SALT(), OILF],
         [MAYO(), ['Garlic clove, crushed', '1', '1'], ['Lemon juice', '10 g', ''], ['Chives, snipped', '15 g', '']],
         ['Soak the chicken in the buttermilk with half the salt, 30 minutes, chilled.',
          'Mix the flour, garlic granules, half the chives and the rest of the salt; press each piece in to coat.',
          HEAT(),
          FRY_B(),
          'Mix the mayonnaise, garlic and lemon juice. ' + PLATE('the last chives')],
         ['Rest the coated pieces 10 minutes so the crust sticks.',
          'Make the aioli an hour ahead and chill it; the garlic mellows.',
          'Air-fry at 200 °C (400 °F) 25 minutes, spraying halfway, to 75 °C (165 °F).']),
    card('08', '08_lemonpepper.jpg', ('Lemon Pepper', 'Tenders'), 'Lemon Pepper', 'Crunchy strips with a cool garlic yogurt dip.',
         [CHK, EGGS, FLOUR(80), ['Panko breadcrumbs', '120 g', ''], ['Lemon pepper seasoning', '8 g', ''], OILF],
         [['Greek yogurt', '150 g', ''], ['Garlic clove, crushed', '1', '1'], ['Flat-leaf parsley, chopped', '5 g', ''],
          ['Lemon', '1', '1']],
         ['Cut the chicken into 2 cm (¾ in) strips; season with half the lemon pepper.',
          'Coat each strip in flour, then egg, then panko mixed with the last lemon pepper.',
          HEAT(170, 340),
          FRY_S(5),
          'Mix the yogurt, garlic and parsley for the dip. ' + PLATE('curls of lemon zest')],
         ['Use one hand for the flour and crumbs and the other for the egg.',
          'Zest the lemon with a peeler for curls, or a fine grater for flecks.',
          'Air fryer: spray the strips; 200 °C (400 °F) 14 minutes, turning, until no pink.']),
    card('09', '09_parmesan.jpg', ('Parmesan', 'Crusted'), 'Parmesan', 'Cheesy crumb crust with a rich marinara dip.',
         [CHK, EGGS, FLOUR(80), ['Panko breadcrumbs', '80 g', ''], ['Parmesan, finely grated', '60 g', ''], OILF],
         [['Passata (tomato purée)', '200 g', ''], ['Garlic clove, crushed', '1', '1'], SALT(3), ['Basil sprig', '1', '1']],
         ['Cut the chicken into 4 cm (1½ in) pieces; mix the panko with most of the parmesan.',
          'Coat each piece in flour, then egg, then the parmesan crumbs.',
          HEAT(170, 340),
          FRY_S(6),
          'Simmer the passata, garlic and salt 10 minutes. Plate for 4 people; top with parmesan and basil.'],
         ['Grate the parmesan finely so it sticks to the crumbs.',
          'If the parmesan browns before the chicken is done, fry at 160 °C (325 °F).',
          'Air fryer: spray the pieces; 190 °C (375 °F) 18 minutes, turning, until no pink.']),
    card('10', '10_coconut.jpg', ('Coconut', 'Fried Chicken'), 'Coconut', 'Crunchy toasted coconut with sweet chilli.',
         [BONE, EGGS, FLOUR(80), ['Desiccated coconut', '100 g', ''], ['Panko breadcrumbs', '50 g', ''], OILF],
         [['Sweet chilli sauce', '120 g', ''], ['Lime juice', '10 g', ''], SALT(3), ['Coriander leaves', 'to finish', 'to finish']],
         ['Mix the coconut with the panko. Season the flour with the salt.',
          'Coat each piece in the flour, then egg, then the coconut crumbs, pressing firmly.',
          HEAT(),
          FRY_B(),
          'Stir the lime juice into the sweet chilli sauce. ' + PLATE('coriander (cilantro)')],
         ['Desiccated coconut is unsweetened, finely shredded dried coconut.',
          'If the coconut darkens too fast, lower the oil to 150 °C (300 °F).',
          'Air fryer: spray the coconut; 190 °C (375 °F) 25 minutes to 75 °C (165 °F).']),
    card('11', '11_peri.jpg', ('Peri-Peri', 'Fried Chicken'), 'Peri-Peri', 'Smoky chilli heat with a cooling lime crema.',
         [BONE, BUTTERMILK, FLOUR(), ['Peri-peri seasoning', '10 g', ''], SALT(3), OILF],
         [['Sour cream', '150 g', ''], ['Lime, zest and juice', '1', '1'], ['Lime wedge', '1', '1']],
         ['Soak the chicken in the buttermilk with half the salt, 30 minutes, chilled.',
          'Mix the flour, most of the peri-peri and the rest of the salt; press each piece in to coat.',
          HEAT(),
          FRY_B(),
          'Mix the sour cream, lime zest and juice. Dust with the last peri-peri; plate for 4 people with the lime.'],
         ['Peri-peri seasoning varies in heat: check the label for mild or hot.',
          'Squeeze the lime wedge over the chicken just before eating.',
          'Air-fry 25 minutes at 200 °C (400 °F) to 75 °C (165 °F); dust with peri-peri.']),
]

content = {
    'dish': 'Fried Chicken', 'series': '11 Fried Chicken Recipes', 'serves': 'Serves 4', 'photos': 'assets/friedchicken',
    'cover': {'photo': 'cover.jpg', 'number': '11', 'title': 'Fried Chicken', 'script': 'With Dips',
              'subtitle': 'Southern to Korean, each with its own dip.', 'label': 'Recipe Cards',
              'meta': [{'icon': 'hat', 'main': 'Easy', 'sub': 'Deep-fry or air-fry'},
                       {'icon': 'clock', 'main': '45–90 min', 'sub': 'Incl. marinating'},
                       {'icon': 'cards', 'main': '11 Recipes', 'sub': 'Full recipe cards'}],
              'swipe': 'Swipe for the full recipe cards'},
    'recipes': R,
    'closing': {'heading': 'Which one will you fry first?', 'save': 'Save this post for later',
                'follow': 'for more easy recipes, made simple.', 'share': 'Share it with your fakeaway buddy.'},
    'accepted_warnings': [
        {'match': 'card 04: no garnish', 'reason': 'the celery sticks sit beside the wings (listed, counted, in step 5)'},
        {'match': 'card 05: no garnish', 'reason': 'the lemon wedge sits beside the chicken (listed, counted, in step 5)'},
        {'match': 'card 09: hot sauce', 'reason': 'the marinara is a warm dip served beside the chicken, not poured onto a set dessert'},
        {'match': 'card 11: no garnish', 'reason': 'the lime wedge sits beside the chicken; step 5 dusts the last peri-peri on top'},
    ],
}
out = Path(__file__).resolve().parents[1] / 'content' / 'friedchicken.json'
out.write_text(json.dumps(content, ensure_ascii=False, indent=1) + '\n')
print('wrote', out, len(R), 'cards')
