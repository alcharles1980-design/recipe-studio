"""Check a post's content file against the skill's rules (skill/references/2-6).

  python tools/validate.py content/pannacotta.json

FAIL = must fix before rendering. WARN = read it and decide. Exit code 1 if anything FAILs.
Ranges for the setting agent, sugar and portion come from RULES (per dish; panna cotta first).
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from us_measures import us_measure  # noqa: E402

RULES = {  # per dish: dishes/<dish>.md explains each range
    'panna cotta': {'gelatin_pct': (1.0, 1.45), 'sugar_pct': (4.0, 11.5), 'portion_g': (110, 130),
                    'bloom_water_x': 5},
    # egg-free mousse in glasses (D20, D21): gelatin as % of the whole mousse incl. the whipped cream; cards set by
    # chocolate, mascarpone or condensed milk + lemon have no gelatin and say so in set_note (dishes/mousse.md)
    'mousse': {'gelatin_pct': (0.5, 1.2), 'sugar_pct': (3.0, 16.0), 'portion_g': (90, 130), 'bloom_water_x': 5,
               'needs_set': True},
    # spaghetti sauces (D23-D26, dishes/spaghetti.md): the base list is the sauce; the pasta is in the second list.
    # portion = sauce per person (aglio e olio is mostly oil, bolognese is heavy); dry pasta 90-110 g a person;
    # pasta water salt 0.25-0.6% of 3-4 l (cacio e pepe and carbonara use less: salty cheese and pork)
    'spaghetti': {'portion_g': (20, 300), 'sugar_pct': (0.0, 3.0), 'pasta_g_per_serving': (90, 110),
                  'salt_g': (8, 25)},
    # omelettes (D27-D30, dishes/omelette.md): one omelette per card; eggs 2-3 a person; the base list is the egg mix
    # (eggs, butter, salt, herbs), so its grams are small; the filling is in the second list
    'omelette': {'portion_g': (5, 400), 'eggs_per_serving': (2, 3)},
    # biryani (D33-D36, dishes/biryani.md): 300 g basmati for 4 = 75 g a person (sources 60-90 g); the base list is
    # the curry (protein, yogurt, paste, spice mix, salt), so its grams per person are wide
    'biryani': {'portion_g': (100, 450), 'rice_g_per_serving': (60, 90)},
    # Thai curries (D40-D42, dishes/thaicurry.md): 300 g jasmine for 4; khao soi is a noodle soup (no rice line)
    'thai curry': {'portion_g': (100, 700), 'rice_g_per_serving': (60, 90)},
    # cookies (D44-D46, dishes/cookies.md): 'Makes 16'; dough + add-ins per cookie 35-55 g (BBC Good Food 150 g butter /
    # 150 g sugar / 200 g flour + 200 g chocolate = 16 ~44 g balls; delicious magazine 12 bigger ones)
    # portion and sugar are of the dough list only (add-ins are in the second list): 25-45 g a cookie, sugar 15-35%
    'cookies': {'portion_g': (25, 45), 'sugar_pct': (15, 35)},
    # salad dressings (D48-D52, dishes/dressings.md): 'Makes 250 ml', so portion = grams of dressing per ml made
    # (oil 0.92 g/ml, creamy bases about 1.0); the 'To serve' salad is not counted
    'dressings': {'portion_g': (0.6, 1.5), 'sugar_pct': (0, 15)},
    # burgers (D54-D57, dishes/burgers.md): makes 4; the patty list per burger (meat 125-150 g, beans more); toppings excluded
    'burgers': {'portion_g': (100, 200), 'sugar_pct': (0, 10)},   # counted lemons / avocado are not weighed
    # fried rice (D59-D61, dishes/friedrice.md): serves 2; the base list carries 400 g COOKED, chilled rice (sources
    # 200-250 g cooked a person for a main); reheated rice must be steaming hot all through (UK FSA; E189)
    'fried rice': {'portion_g': (200, 450), 'rice_g_per_serving': (180, 250), 'reheat_rice': True},
    # couscous (D65-D67, dishes/couscous.md): serves 4; 250 g dry couscous (sources 240-320 g for 4) soaked in boiling
    # stock 1.1-1.6 x its weight (Saga 1:1.5, taming twins 1.25, the foodz table 1.2); E196
    # giant (pearl) couscous is simmered: 250 g in 500 ml stock (Pinch of Nom, Asda 300 g / 1 l, Siemens), 1.6-2.4 x (D69)
    # cheesecake (D77-D79, dishes/cheesecake.md): 20 cm tin serves 10; a slice 80-160 g; sugar 8-30% of the filling
    'cheesecake': {'portion_g': (70, 170), 'sugar_pct': (6, 30)},
    # fried chicken (D71-D74, dishes/friedchicken.md): serves 4; 700 g boneless thigh (175 g a person; wings 1 kg = 250 g
    # on the bone); frying oil (ml) is not eaten and is not counted
    'fried chicken': {'portion_g': (150, 550)},   # bone-in 1200 g for 4 (D76)
    'couscous': {'portion_g': (150, 350), 'couscous_g_per_serving': (55, 85), 'couscous_liquid': (1.1, 1.6),
                 'giant_couscous_liquid': (1.6, 2.4)},
}
# UK / US / cook's synonyms: one card must use one name (round 3)
SYNONYMS = [('vanilla bean', 'vanilla pod'), ('heavy cream', 'double cream'), ('icing sugar', 'powdered sugar'),
            ('cornflour', 'cornstarch'), ('caster sugar', 'superfine sugar'), ('coriander', 'cilantro')]
# share of the fruit's weight that passes a fine sieve as purée (round 5: raspberry seeds and the pulp on them
# take 20-35%; blueberry skins about 20-25%). Conservative middles; key = text inside the fruit word.
FRUIT_YIELD = {'raspberr': 0.70, 'blackberr': 0.65, 'strawberr': 0.85, 'blueberr': 0.78, 'cherr': 0.80,
               'mango': 0.95, 'peach': 0.90}
ALCOHOL = ['rum', 'brandy', 'cognac', 'marsala', 'liqueur', 'amaretto', 'kahlua', 'baileys', 'whisky', 'whiskey',
           'bourbon', 'vodka', 'gin', 'wine', 'prosecco', 'champagne', 'sherry', 'port', 'limoncello', 'grand marnier',
           'kirsch', 'cointreau', 'triple sec', 'frangelico', 'tia maria', 'cider', 'stout', 'beer', 'ale', 'sake',
           'mirin', 'calvados', 'armagnac', 'madeira', 'vermouth', 'sambuca', 'ouzo', 'tequila', 'mezcal']
# whole words only: "rum" must not fire on "crumbs", "port" on "portion", "gin" on "ginger" (review r8 note)
ALCOHOL_RE = re.compile(r'\b(' + '|'.join(re.escape(a) for a in ALCOHOL) + r')s?\b')   # plurals too
NOT_ALCOHOL = ['brandy snap', 'vinegar']   # wine and cider vinegars carry no meaningful alcohol (dressing post)                       # biscuits named after a drink (review r9 note)


def has_alcohol(name):
    import unicodedata
    low = unicodedata.normalize('NFKD', name.lower()).encode('ascii', 'ignore').decode().replace("'", '')
    return bool(ALCOHOL_RE.search(low)) and not any(n in low for n in NOT_ALCOHOL)
ENZYME_FRUITS = ['pineapple', 'kiwi', 'mango', 'papaya', 'fig', 'guava', 'ginger']
SAFE_WORDS = ['tinned', 'canned', 'cooked', 'simmer', 'boil', 'heat the purée', 'heated']
STOP = {'heavy', 'whole', 'fresh', 'dark', 'white', 'cold', 'warm', 'hot', 'full', 'fat', 'full-fat', 'culinary',
        'grade', 'bloom', 'sieved', 'split', 'chopped', 'toasted', 'flaky', 'sea', 'shards', 'curls', 'wild', 'pulp'}
QTY = re.compile(r'^(\d+(\.\d+)?\s?(g|kg|ml)|\d+½?|½|\d+ (lime|lemon|orange|large|medium|small)s?|to finish|to serve)$')   # 'to serve': a salad listed under a dressing (dressing post)

out = {'FAIL': [], 'WARN': [], 'OK': []}


def say(level, where, msg):
    out[level].append(f'{where}: {msg}')


def grams(q):
    m = re.match(r'^(\d+(\.\d+)?)\s?g$', q.strip())
    return float(m.group(1)) if m else None


def words(name):
    base = re.sub(r'\(.*?\)', ' ', name.lower()).replace(',', ' ').replace('&', ' ')
    return [w.rstrip('s') for w in re.findall(r"[a-zéè\-]+", base) if len(w) > 3 and w not in STOP]


def check(path):
    c = json.loads(Path(path).read_text())
    rules = RULES.get(c.get('dish', '').lower(), {})
    if not rules:
        say('FAIL', 'dish', f"no ratio rules for '{c.get('dish')}' in RULES - add them with the dish brief")
    for k in ('dish', 'series', 'serves', 'photos', 'cover', 'recipes', 'closing'):
        if k not in c:
            say('FAIL', 'file', f'missing field {k}')
    if out['FAIL']:
        return
    photo_dir = ROOT / c['photos']
    cv = c['cover']
    for k in ('photo', 'number', 'title', 'script', 'label', 'subtitle', 'meta', 'swipe'):
        if k not in cv:
            say('FAIL', 'cover', f'missing {k}')
    if len(cv.get('meta', [])) != 3:
        say('FAIL', 'cover', 'meta must have 3 badges (Easy, time, cards)')
    if not (photo_dir / cv.get('photo', '')).exists():
        say('FAIL', 'cover', f"photo not found: {cv.get('photo')}")
    if len(cv.get('subtitle', '')) > 52:
        say('WARN', 'cover', f"subtitle {len(cv['subtitle'])} chars (aim <= 50)")
    n_rec = len(c['recipes'])
    if cv.get('number') != str(n_rec):
        say('FAIL', 'cover', f"number {cv.get('number')} but {n_rec} recipes")
    serves = re.search(r'\d+', c['serves'])
    serves = int(serves.group()) if serves else None
    seen = {'short': set(), 'tagline': set(), 'notes': {}}
    all_degrees_ok = True
    for i, r in enumerate(c['recipes'], 1):
        w = f"card {r.get('n', i)}"
        if r.get('n') != f'{i:02d}':
            say('FAIL', w, f"numbering: expected {i:02d}")
        if not (photo_dir / r.get('photo', '')).exists():
            say('FAIL', w, f"photo not found: {r.get('photo')}")
        # names
        if len(r.get('title', [])) != 2:
            say('FAIL', w, 'title must be 2 lines')
        for t in r.get('title', []):
            if len(t) > 18:
                say('WARN', w, f"title line '{t}' {len(t)} chars (aim <= 16; it will shrink)")
        for k, lim in (('short', 18), ('tagline', 56)):
            v = r.get(k, '')
            if len(v) > lim:
                say('WARN', w, f"{k} {len(v)} chars (aim <= {lim})")
            if v.lower() in seen[k]:
                say('FAIL', w, f"{k} repeated: '{v}'")
            seen[k].add(v.lower())
        # lists
        base, sauce = r.get('base', []), r.get('sauce', [])
        if not 1 <= len(base) <= 6:
            say('FAIL', w, f'base has {len(base)} lines (max 6)')
        if len(sauce) > 4:
            say('FAIL', w, f'sauce & garnish has {len(sauce)} lines (max 4)')
        for item in base + sauce:
            name, q = item[0], item[1]
            if len(name) > 26:
                say('WARN', w, f"ingredient name '{name}' {len(name)} chars (aim <= 24)")
            if not QTY.match(q.strip()):
                say('FAIL', w, f"quantity format '{q}' for {name}")
            if len(item) < 3 or not item[2]:
                say('FAIL', w, f"no US measure for {name} (run: python tools/us_measures.py fill FILE)")
            else:
                try:
                    want, err = us_measure(name, q)
                    if round(err, 4) > 0.10:      # exactly 10% passes
                        say('WARN', w, f"US measure for {name} ({q} = {want}) is {err * 100:.0f}% off: "
                                       f"choose a UK amount that converts within 10%")
                    if want != item[2]:
                        say('WARN', w, f"US measure for {name}: '{item[2]}', tool gives '{want}'")
                except KeyError as e:
                    say('FAIL', w, str(e))
        # method and tips
        method, notes = r.get('method', []), r.get('notes', [])
        if len(method) != 5:
            say('FAIL', w, f'method has {len(method)} steps (must be 5)')
        if len(notes) != 3:
            say('FAIL', w, f'Quick Tips has {len(notes)} (must be 3)')
        for s in method:
            if len(s) > 112:
                say('WARN', w, f'step {len(s)} chars (aim <= 110): {s[:40]}...')
        for s in notes:
            if len(s) > 84:
                say('WARN', w, f'tip {len(s)} chars (aim <= 80): {s[:40]}...')
            seen['notes'].setdefault(s.lower(), []).append(r['n'])
        for s in method + notes:
            for m in re.finditer(r'°C', s):
                if '°F' not in s[m.end():m.end() + 20]:
                    say('FAIL', w, f"°C without °F: '{s[:50]}...'")
                    all_degrees_ok = False
        text = ' '.join(method + notes).lower()
        # E147 (spaghetti r1): a lone 'l' after a number reads as a digit ("4 l" -> "41") in the card font
        for s_ in method + notes:
            if re.search(r'\b\d+(\.\d+)? l\b', s_):
                say('WARN', w, f"write 'litres', not 'l' (reads as a digit at phone size): '{s_[:50]}...'")
        # E140 (mousse r2): a heated base cooled before it is folded into whipped cream needs a doneness cue
        for i, st in enumerate(method):
            if re.search(r'\bcool\b', st.lower()) and any('fold' in x.lower() for x in method[i + 1:]) \
                    and not re.search(r'just warm|lukewarm|room temperature', st.lower()):
                say('WARN', w, f"cools a base before folding it into cream with no cue - add 'until just warm': '{st[:50]}...'")
        # rules added after the first independent review (7 Dec 2026)
        for st in method:
            low = st.lower()
            if 'amber' in low and re.search(r'whisk in|stir in|add ', low) and 'slowly' not in low \
                    and not any('spit' in t.lower() or 'slowly' in t.lower() for t in notes):
                say('FAIL', w, f"hot caramel without 'slowly' or a spitting warning: '{st[:50]}...'")
            if 'purée' in low and 'off the heat' in low and 'cool' not in low:
                say('FAIL', w, f"purée into the hot base with no cooling: '{st[:50]}...'")
            for m in re.finditer(r'\bcool\b', low):
                if not re.search(r'minute|hour|room temperature', low[m.end():m.end() + 30]):
                    say('WARN', w, f"'cool' with no time: '{st[:50]}...'")
            if re.search(r'\b(?:warm|hot) (cream|milk|coconut milk|water|espresso)', low) and not re.search(r'steaming|heat|simmer', low):
                say('WARN', w, f"'warm ...' with no heating cue - say 'steaming' or how to warm it: '{st[:50]}...'")
            if '80–85' in st and 'boil' not in low:
                say('WARN', w, f"heats to 80–85 °C without 'Do not boil.': '{st[:50]}...'")
        last = method[-1].lower() if method else ''
        if re.search(r'amber|simmer|steaming|warm the', last):
            # round 3: the cooling must come AFTER the last thing added, not part-way through
            adds = list(re.finditer(r'whisk in|stir in|\badd\b|pour|simmer|warm the|sieve', last))
            tail = last[adds[-1].end():] if adds else last
            if 'cool' not in tail:
                say('WARN', w, 'hot sauce with no cooling time before it meets the panna cotta '
                    '(the last step must end with "cool N minutes")')
        # rules added after the third independent review (7 Dec 2026)
        for st in method:
            low = st.lower()
            m = re.search(r'amber[^.]*?(whisk in|stir in|\badd\b)', low)
            if m and not re.search(r'steaming|\bhot\b|heated|warmed', low[m.end():]):
                say('WARN', w, f"liquid into hot caramel with no heating cue (say 'steaming'): '{st[:50]}...'")
        listed = ' '.join(x[0].lower() for x in base + sauce)
        for a, b in SYNONYMS:
            for x, y in ((a, b), (b, a)):
                said = ' '.join(method + notes).lower()
                # a US gloss in brackets is E149's fix, not a second name: "coriander (cilantro)"
                glossed = re.search(rf'{x} \((us: )?{y}\)|{y} \((us: )?{x}\)', said)
                if x in listed and y in said and not glossed:
                    say('WARN', w, f"two names for one ingredient: list says '{x}', text says '{y}'")
        # rules added after the fifth review (7 Dec 2026)
        for s_ in method + notes:
            low = s_.lower()
            # E160: pregnancy advice keeps the source's condition (NHS: cheese pasteurised; smoked or cured fish
            # heated until steaming hot) - never a safety claim the source does not make
            if 'pregnan' in low:
                if 'cheese' in low and 'pasteuri' not in low:
                    say('FAIL', w, f"pregnancy advice for a cheese must say pasteurised (E160): '{s_[:50]}...'")
                if re.search(r'smoked|salmon|cured|gravlax', low) and 'steaming' not in low:
                    say('FAIL', w, f"pregnancy advice for smoked or cured fish must say heat until steaming hot (E160): '{s_[:50]}...'")
            # a US amount written in a step or tip must be the one the tool gives for that ingredient
            for m in re.finditer(r'(\d+(?:\.\d+)?) g \(([^)]+)\)', s_):
                cands = [x[0] for x in base + sauce if any(wd in low for wd in words(x[0]))]
                got = []
                for nm in cands:
                    try:
                        got.append(us_measure(nm, f'{m.group(1)} g')[0])
                    except (KeyError, ValueError):
                        pass
                if got and m.group(2) not in got:
                    say('WARN', w, f"US amount in text '{m.group(1)} g ({m.group(2)})', the tool gives {sorted(set(got))}")
            # fruit blended for a sieved purée must cover the sieve's loss
            for m in re.finditer(r'blend (\d+) g[^;.]*?(\b[a-z]+(?:berr(?:y|ies)|mango|cherr(?:y|ies)|peach(?:es)?)\b)', low):
                fruit = next((k for k in FRUIT_YIELD if k in m.group(2)), None)
                line = next((x for x in base if 'purée' in x[0].lower() and 'sieved' in x[0].lower() and fruit
                             and fruit in x[0].lower()), None)
                if fruit and line and grams(line[1]):
                    gets = int(m.group(1)) * FRUIT_YIELD[fruit]
                    if gets < grams(line[1]):
                        say('WARN', w, f"{m.group(1)} g of {m.group(2)} gives about {gets:.0f} g sieved purée "
                            f"(yield {FRUIT_YIELD[fruit]:.0%}); the card needs {line[1]}")
        # catalogue E58: raw or lightly cooked egg (salmonella) - pasteurised eggs, or cook the egg mixture to 70 °C
        egg_lines = [x[0] for x in base + sauce if re.search(r'\beggs?\b|\begg (white|yolk)', x[0].lower()) and 'noodle' not in x[0].lower()]
        if egg_lines and not all('pasteuri' in n.lower() for n in egg_lines):
            cooked = any(re.search(r'egg|yolk|custard', st.lower()) and any(int(t) >= 70 for t in re.findall(r'(\d{2,3})\s*°C', st))
                         for st in method)
            # omelettes and scrambles: the visible doneness cue for 71 °C / 160 °F (Egg Safety Center; D29)
            cooked = cooked or any(re.search(r'no (visible )?liquid egg', st.lower()) for st in method)
            # fried eggs (fried rice post): whites and yolks firm (UK FSA advice for people at higher risk)
            cooked = cooked or any(re.search(r'whites? and yolks? (are )?(firm|solid)', st.lower()) for st in method)
            # E190 (fried rice post, D63): a runny yolk only with British Lion eggs (UK FSA 2017), the whites fully set,
            # and a note telling readers with other eggs to cook the yolk firm
            lion = any('british lion' in n.lower() for n in egg_lines) and any('british lion' in t.lower() and 'firm' in t.lower() for t in notes)
            cooked = cooked or (lion and any(re.search(r'whites? (are )?(fully )?set', st.lower()) for st in method))
            # hard-boiled eggs (biryani post): a 'hard-boiled' line or a step that boils the eggs for N minutes
            cooked = cooked or all('boiled' in n.lower() for n in egg_lines) or \
                any(re.search(r'boil the eggs? (for )?\d+ minutes', st.lower()) for st in method)
            # baked dough (cookie post, 8 Dec 2026): an oven at 150 °C+ and a bake of 8+ minutes cooks the egg through
            oven = any(int(t) >= 150 for st in method for t in re.findall(r'(\d{3})\s*°C', st) if re.search(r'oven', st.lower()))
            cooked = cooked or (oven and any(re.search(r'\bbake \d+', st.lower()) for st in method))
            # egg-and-crumb coating deep-fried (fried chicken post, E205): frying at 150 °C+ cooks the thin egg layer through
            fried = (any(int(t) >= 150 for st in method for t in re.findall(r'(\d{3})\s*°C', st))
                     and any(re.search(r'\bfry\b', st.lower()) for st in method))   # heat and fry may be separate steps
            cooked = cooked or (fried and any(re.search(r'\bthen (beaten )?egg\b', st.lower()) for st in method))
            if not cooked:
                say('FAIL', w, "raw egg: say 'pasteurised' in the line, or cook the egg mixture to 70 °C (158 °F) in a step")
        # catalogue E163: raw meat, poultry, fish or prawns need a visible doneness cue in a step (biryani post)
        raw = [x[0] for x in base + sauce if re.search(r'chicken|lamb|beef|pork|mince|prawn|shrimp|fish|cod|salmon fillet', x[0].lower())
               and not re.search(r'stock|smoked|cooked|sauce', x[0].lower())]
        # a visible cue only - 'until cooked' is not one (biryani r1#1)
        if raw and not any(re.search(r'no pink|until (just )?(tender|opaque|pink and opaque)|no longer pink|until (the )?[\w ]+ (is|are) (tender|opaque)|flakes|°C',
                                     st.lower()) for st in method):
            say('FAIL', w, f"raw {', '.join(raw)}: a step must give a doneness cue ('no pink left', 'until tender', 'opaque', 'flakes') (E163)")
        # catalogue E59: alcohol - an alcohol-free swap in a tip, and a caption note (E100)
        alc = [x[0] for x in base + sauce if has_alcohol(x[0])]
        if alc and not any(re.search(r'alcohol-free|leave (it|them) out|non-alcoholic|instead of the', t.lower()) for t in notes):
            say('WARN', w, f"contains alcohol ({', '.join(alc)}): give an alcohol-free swap in a tip; note it in the caption")
        # catalogue E14: the same ingredient word starts two lines of one list (r4 #9)
        for lst, nm in ((base, 'base'), (sauce, 'sauce & garnish')):
            heads = [re.sub(r'\s*\(.*?\)', '', x[0].split(',')[0]).strip().lower() for x in lst]
            for h in sorted({h for h in heads if heads.count(h) > 1}):
                say('WARN', w, f"'{h}' starts two lines of the {nm} list - name the garnish line differently ('Fresh ...')")
        # catalogue E18: a sieved purée the cook makes must say how much fruit to blend (r4 #8)
        for x in base + sauce:
            if 'purée' in x[0].lower() and 'sieved' in x[0].lower() and not re.search(r'\bblend \d+', ' '.join(method + notes).lower()):
                say('WARN', w, f"'{x[0]}': no step or tip says how much fruit to blend for it ('Blend N g (US) ...')")
        # catalogue E169: a vegan / plant-based claim the list cannot back (Thai curry r1#6)
        claim_text = ' '.join([r.get('tagline', '')] + notes).lower()
        if re.search(r'plant-based|plant-powered|\bvegan\b', claim_text):   # burger r1#4: 'plant-powered' too
            bad = [x[0] for x in base + sauce if re.search(r'fish sauce|shrimp|prawn|anchov|honey|egg\b|butter|cream|milk', x[0].lower())
                   and not re.search(r'coconut|vegan|plant|oat|soy', x[0].lower())]
            bad += [x[0] for x in base + sauce if 'paste' in x[0].lower() and 'vegan' not in x[0].lower()]
            if bad:
                say('FAIL', w, f"says vegan / plant-based but these lines are not: {bad}")
        # catalogue E188: frozen vegetables or berries eaten uncooked (UK FSA / FSS / PHE 2018 listeria advice; FSAI on berries)
        for t in method + notes:
            lt = t.lower()
            if re.search(r'\bfrozen\b', lt) and re.search(r'thaw|defrost|work|use', lt) and not re.search(r'cook|simmer|boil|bake|roast|fry', lt):
                say('FAIL', w, f'frozen produce used uncooked - say to cook it first (E188): {t[:60]!r}')
        # catalogue E189: fried rice reheats cooked rice - the method must take it to steaming hot all through (UK FSA)
        if RULES.get(c['dish'].lower(), {}).get('reheat_rice') and not any('steaming hot' in t.lower() for t in method):
            say('FAIL', w, 'reheated rice: a step must say "until steaming hot all through" (E189)')
        # catalogue E192: a gluten-free swap must name a product labelled gluten-free (friedrice r1#16)
        for t in notes:
            if 'gluten-free' in t.lower() and 'labelled gluten-free' not in t.lower():
                say('FAIL', w, f'gluten-free swap: say "labelled gluten-free" (E192): {t[:60]!r}')
        # catalogue E172: a time claim in a tagline (Thai curry r1#10) - times live on the cover badge and in the steps
        if re.search(r'\d+\s*(min|minutes|hours?|h)\b', r.get('tagline', '').lower()):
            say('FAIL', w, f"tagline gives a time: {r.get('tagline')!r} (times go on the cover badge and in the steps)")
        # catalogue E173: 'kaffir' is a slur in South Africa - makrut lime leaves (Thai curry r1#14)
        if re.search(r'kaffir', json.dumps(r, ensure_ascii=False).lower()):
            say('FAIL', w, "say 'makrut lime' rather than 'kaffir lime'")
        # catalogue E95: a tagline repeats a content word (r4 #10)
        tw = [t for t in re.findall(r"[a-zé]+", r.get('tagline', '').lower()) if len(t) > 4]
        for t in sorted({t for t in tw if tw.count(t) > 1}):
            say('WARN', w, f"tagline repeats the word '{t}'")
        for m in re.finditer(r'sieve (?:for )?the (\w+)', ' '.join(method + notes).lower()):
            items = [x[0].lower() for x in base + sauce if m.group(1) in x[0].lower()]
            if items and not any('sieved' in i for i in items):
                say('WARN', w, f"a step or tip sieves the {m.group(1)}, but its list line does not say ', sieved'")
        for x in sauce:
            if x[1] in ('to finish', 'to serve') and re.search(r'cherr(?!y tomato)|olive|\bdates?\b|lychee|apricot|plum', x[0].lower()) \
                    and 'pitted' not in x[0].lower() and not re.search(r'stone|pitted', ' '.join(method + notes).lower()):
                say('WARN', w, f"'{x[0]}' on top keeps its stone: say so in a tip (stone in) or pit it (E139)")
        # a last step that says what goes on top also names the garnish (omelette post: 'top with the last pinch of cheddar')
        if not any(x[1] in ('to finish', 'to serve') for x in sauce) and not any('top' in t.lower() for t in notes + method[-1:]):
            say('WARN', w, 'no garnish: no "to finish" line and no tip says what goes on top')
        base2 = [(x[0], x[1]) for x in base]
        sauce2 = [(x[0], x[1]) for x in sauce]
        for s_ in method + notes:
            for m in re.finditer(r'\b\d+(\.\d+)? g\b', s_):
                tail = s_[m.end():m.end() + 16]
                if not re.search(r'\(|cup|tbsp|tsp|oz', tail):
                    say('FAIL', w, f"grams without a US measure in text: '{s_[:50]}...'")
        for name, q in base2:
            ws = words(name)
            if ws and not any(x in text for x in ws):
                say('WARN', w, f"base item '{name}' not mentioned in the method or tips")
        for name, q in sauce2:
            ws = words(name)
            if q not in ('to finish', 'to serve') and ws and not any(x in text for x in ws):
                say('WARN', w, f"sauce item '{name}' not mentioned in the method or tips")
        # enzyme fruits
        names = ' '.join(n.lower() for n, _ in base2)
        for f in ENZYME_FRUITS:
            if f in names and 'gelatin' in names:
                line = next(n.lower() for n, _ in base2 if f in n.lower())
                safe_line = any(s in line for s in SAFE_WORDS)
                safe_tip = any(f in t.lower() and any(s in t.lower() for s in SAFE_WORDS) for t in notes + method)
                if not (safe_line and safe_tip):
                    say('FAIL', w, f"{f} with gelatin: the list must say tinned/cooked and a tip or step must explain it")
        # ratios
        g_list = [(n, grams(q)) for n, q in base2]
        total = sum(g for _, g in g_list if g)
        gel = next((g for n, g in g_list if 'gelatin' in n.lower() and g), None)
        water = next((g for n, g in g_list if 'water' in n.lower() and g), None)
        sugar = next((g for n, g in g_list if re.match(r'(icing |caster |granulated |brown )?sugar', n.lower()) and g), None)
        if rules and total:
            if rules.get('needs_set') and not gel and not r.get('set_note'):
                say('FAIL', w, 'nothing sets this card: add gelatin, or a set_note naming what sets it '
                               '(chocolate, mascarpone, condensed milk + lemon)')
            if gel:
                pct = 100 * gel / total
                lo, hi = rules['gelatin_pct']
                if not lo <= pct <= hi:
                    lvl = 'WARN' if r.get('set_note') else 'FAIL'
                    say(lvl, w, f"gelatin {pct:.2f}% of base (range {lo}-{hi}%)"
                        + (f" - set_note: {r['set_note']}" if r.get('set_note') else ' - add set_note if intended'))
                if water and abs(water - gel * rules['bloom_water_x']) > 2:
                    say('WARN', w, f"bloom water {water:g} g, expected about {gel * rules['bloom_water_x']:g} g")
            if sugar:
                sp = 100 * sugar / total
                lo, hi = rules['sugar_pct']
                if not lo <= sp <= hi:
                    say('WARN', w, f'sugar {sp:.1f}% of base (range {lo}-{hi}%)')
            if serves:
                por = total / serves
                lo, hi = rules['portion_g']
                if not lo <= por <= hi:
                    say('WARN', w, f'portion {por:.0f} g (range {lo}-{hi} g)')
            if rules.get('pasta_g_per_serving') and serves:
                pasta = next((grams(q) for n, q in base2 + sauce2 if re.search(r'spaghetti|linguine|pasta', n.lower())), None)
                lo, hi = rules['pasta_g_per_serving']
                if not pasta:
                    say('FAIL', w, 'no weighed pasta line (e.g. "Spaghetti 400 g")')
                elif not lo <= pasta / serves <= hi:
                    say('WARN', w, f'pasta {pasta / serves:.0f} g a person (range {lo}-{hi} g)')
            if rules.get('couscous_g_per_serving') and serves:   # catalogue E196 (couscous post)
                cc = next((grams(q) for n, q in base2 + sauce2 if re.match(r'(giant )?couscous\b', n.lower())), None)
                liq = next((grams(q) for n, q in base2 + sauce2 if re.search(r'\bstock\b|\bwater\b', n.lower())), None)
                lo, hi = rules['couscous_g_per_serving']
                if not cc or not liq:
                    say('FAIL', w, 'couscous: needs a weighed couscous line and a weighed stock or water line (E196)')
                else:
                    if not lo <= cc / serves <= hi:
                        say('WARN', w, f'couscous {cc / serves:.0f} g a person (range {lo}-{hi} g)')
                    giant = any('giant' in n.lower() for n, q in base2)
                    rlo, rhi = rules['giant_couscous_liquid' if giant else 'couscous_liquid']
                    if not rlo <= liq / cc <= rhi:
                        say('FAIL', w, f'couscous: liquid {liq / cc:.2f} x the couscous (range {rlo}-{rhi}; E196)')
            if rules.get('rice_g_per_serving') and serves:
                rice = next((grams(q) for n, q in base2 + sauce2 if re.search(r'\brice\b', n.lower())), None)
                lo, hi = rules['rice_g_per_serving']
                noodles = any('noodle' in n.lower() for n, q in base2 + sauce2)
                if not rice and not noodles:          # a noodle soup (khao soi) has no rice line
                    say('FAIL', w, 'no weighed rice line (e.g. "Basmati rice 300 g")')
                elif rice and not lo <= rice / serves <= hi:
                    say('WARN', w, f'rice {rice / serves:.0f} g a person (range {lo}-{hi} g)')
            if rules.get('eggs_per_serving') and serves:
                eggs = sum(int(q) for n, q in base2 + sauce2 if re.search(r'\beggs?\b', n.lower()) and q.strip().isdigit())
                lo, hi = rules['eggs_per_serving']
                if not lo <= eggs / serves <= hi:
                    say('WARN', w, f'{eggs / serves:g} eggs a person (range {lo}-{hi})')
            if rules.get('salt_g'):
                salt = next((grams(q) for n, q in base2 + sauce2 if 'salt' in n.lower() and 'flaky' not in n.lower()), None)
                lo, hi = rules['salt_g']
                if salt and not lo <= salt <= hi:
                    say('WARN', w, f'pasta-water salt {salt:g} g (range {lo}-{hi} g)')
            say('OK', w, f"base {total:g} g, portion {total / serves:.0f} g" if serves else f'base {total:g} g'
                + (f", gelatin {100 * gel / total:.2f}%" if gel else ''))
            if gel:
                out['OK'][-1] += f", gelatin {100 * gel / total:.2f}%, sugar {100 * (sugar or 0) / total:.1f}%"
        # one serving (an omelette): the dish itself is the portion, so there is nothing to divide
        # a yield in ml (dressings) is not a count of portions to name in the method
        if serves and serves > 1 and not re.search(r'\d+\s*ml', c['serves']) and not any(re.search(rf'\b{serves}\b[^.]*?(mould|ramekin|glass|portion|serving|cup|bowl|plate|ball|cookie|patt|people)', s) for s in method):
            say('WARN', w, f'method never says {serves} (moulds/portions) to match "{c["serves"]}"')
    cores = {}
    for r in c['recipes']:
        for item in r['base'] + r['sauce']:
            name = item[0].split(',')[0].strip()
            core = re.sub(r'\s*\(.*?\)', '', name).strip().lower()
            cores.setdefault(core, set()).add(name)
    for core, names in cores.items():
        if len(names) > 1:
            say('WARN', 'names', f"one ingredient, several names: {sorted(names)}")
    for s, cards in seen['notes'].items():
        if len(cards) > 1:
            say('WARN', 'tips', f"same tip on cards {', '.join(cards)}: {s[:50]}...")
    if all_degrees_ok:
        say('OK', 'temperatures', 'every °C has its °F')


if __name__ == '__main__':
    check(sys.argv[1])
    for lvl in ('FAIL', 'WARN', 'OK'):
        for line in out[lvl]:
            print(f'{lvl:4s}  {line}')
    print(f"\n{len(out['FAIL'])} FAIL, {len(out['WARN'])} WARN")
    sys.exit(1 if out['FAIL'] else 0)
