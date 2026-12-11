"""Caption pack for a post: caption, 5 hashtags, alt text per slide, allergen line - built and checked.

  python tools/caption.py check content/<dish>_caption.json    # 0 FAIL needed (precheck runs this too)
  python tools/caption.py export content/<dish>_caption.json   # writes slides/<dish>/caption.txt, alt_text.txt, POSTING.md

The caption file holds only what a person writes (hook, intro, tips, save line, question, hashtags, alt text). The
flavour list and the allergen line are GENERATED from the recipe cards, so they cannot drift from the slides
(catalogue E100, E105). Rules (catalogue ids in brackets):
  - caption <= 2,200 characters (E104); the hook (first line) <= 125 characters, names the dish (E105)
  - at most 5 hashtags in the whole caption, lower-case letters and digits, no repeats (E102)
  - alt text for every slide, <= 100 characters, naming the dish and, on a card, its flavour; cards say "recipe card"
    (E103)
  - a save line and a send/share line, and a question (E107); no claims the post cannot back (E106)
Instagram facts behind the limits: docs/INSTAGRAM_RULES.md.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from validate import has_alcohol  # noqa: E402  (one alcohol list for the cards and the caption)
CAPTION_MAX = 2200          # Instagram caption limit
HOOK_MAX = 125              # shown before "more" in the feed
ALT_MAX = 100               # the app's limit is unpublished (API: 1,000); 100 is the most conservative figure quoted
HASHTAG_MAX = 5             # Instagram's limit since Dec 2025
# claims a recipe post cannot back without testing or lab work (E106)
BANNED = ['kitchen-tested', 'tested recipe', 'tried and tested', 'healthy', 'guilt-free', 'guilt free', 'sugar-free',
          'keto', 'gluten-free', 'vegan', 'vegetarian-friendly', 'best ever', 'authentic', 'guaranteed', 'foolproof',
          'clinically', 'superfood', 'detox']

# UK FSA's 14 allergens that can appear in desserts, plus gelatin and caffeine notes. EVERY matching rule counts
# (white chocolate = milk + soy; peanut butter = peanuts); see PLANT for plant "milks" and "butters".
ALLERGEN_RULES = [
    ('white chocolate', ['milk', 'soy']), ('milk chocolate', ['milk', 'soy']), ('chocolate', ['soy']),
    ('choc ', ['soy']), ('nutella', ['hazelnut', 'milk', 'soy']),
    ('buttermilk', ['milk']), ('butter', ['milk']), ('ghee', ['milk']), ('cream cheese', ['milk']),
    ('mascarpone', ['milk']), ('ricotta', ['milk']), ('crème fraîche', ['milk']), ('creme fraiche', ['milk']),
    ('quark', ['milk']), ('kefir', ['milk']), ('whey', ['milk']), ('custard', ['milk', 'eggs']),
    ('cream', ['milk']), ('milk', ['milk']), ('yogurt', ['milk']), ('yoghurt', ['milk']), ('cheese', ['milk']), ('cheddar', ['milk']), ('mozzarella', ['milk']), ('brie', ['milk']), ('halloumi', ['milk', 'rennet_often']),
    ('parmesan', ['milk']), ('brioche', ['gluten', 'eggs', 'milk']), ('burger sauce', ['eggs', 'mustard']),
    ('pesto', ['milk', 'pesto_nuts', 'pine nuts']), ('gochujang', ['gluten', 'soy_plain']),
    ('pistachio', ['pistachio']), ('almond', ['almond']), ('marzipan', ['almond']), ('frangipane', ['almond', 'eggs', 'milk', 'gluten']),
    ('hazelnut', ['hazelnut']), ('walnut', ['walnut']), ('pecan', ['pecan']), ('cashew', ['cashew']),
    ('macadamia', ['macadamia']), ('brazil nut', ['brazil nut']), ('peanut', ['peanuts']),
    ('egg', ['eggs']), ('meringue', ['eggs']), ('lemon curd', ['eggs', 'milk']), ('mayonnaise', ['eggs']),
    ('flour', ['gluten']), ('biscuit', ['gluten']), ('cookie', ['gluten']), ('sponge', ['gluten', 'eggs']),
    ('wafer', ['gluten']), ('shortbread', ['gluten', 'milk']), ('graham', ['gluten']), ('digestive', ['gluten']),
    ('praline', ['praline']),
    ('ladyfinger', ['gluten', 'eggs']), ('savoiardi', ['gluten', 'eggs']), ('breadcrumb', ['gluten']),
    ('sesame', ['sesame']), ('tahini', ['sesame']), ('halva', ['sesame']), ('soy', ['soy_plain']),
    # savoury dishes (spaghetti post, 7 Dec 2026): pasta, hard cheeses (milk + animal rennet), fish and shellfish,
    # celery, mustard; pine nuts are a seed, not one of the 14, but named so nut-allergic readers can check
    ('spaghetti', ['gluten']), ('pasta', ['gluten']), ('linguine', ['gluten']), ('fettuccine', ['gluten']),
    ('penne', ['gluten']), ('noodle', ['gluten']),
    ('parmesan', ['milk', 'rennet']), ('parmigiano', ['milk', 'rennet']), ('pecorino', ['milk', 'rennet']),
    ('grana padano', ['milk', 'rennet']),
    # omelette post (8 Dec 2026): Gruyère and Emmental (AOP rules) are made with animal rennet too
    ('gruyère', ['milk', 'rennet']), ('gruyere', ['milk', 'rennet']), ('emmental', ['milk', 'rennet']), ('swiss cheese', ['milk', 'rennet']),
    ('feta', ['milk', 'rennet_often']), ('blue cheese', ['milk', 'rennet_often']), ("goat's cheese", ['milk', 'rennet_often']),
    ('wine vinegar', ['sulphites_vinegar']), ('balsamic', ['sulphites_vinegar']), ('dijon', ['sulphites_vinegar']),
    ('wholegrain mustard', ['sulphites_vinegar']), ('gherkin', ['sulphites_vinegar']), ('pickle', ['sulphites_vinegar']), ('roasted red pepper', ['sulphites_vinegar']),     # PDO feta: traditional rennet; many brands vegetarian (omelette r1#29)
    # biryani post (8 Dec 2026): white fish fillets; shop-bought crispy onions are usually coated in wheat flour
    # Thai curry post (8 Dec 2026): fish sauce; soy sauce is usually wheat-brewed; tofu; pastes often hold shrimp paste
    ('fish sauce', ['fish']), ('soy sauce', ['soy_sauce', 'gluten']), ('tofu', ['soy_plain']),
    ('curry paste', ['curry_paste']), ('panang', ['panang']), ('speculoos', ['speculoos']), ('miso', ['soy_plain', 'miso_gluten']), ('honey', ['honey']), ('mayonnaise', ['mayo_mustard']), ('crouton', ['gluten']), ('worcestershire', ['fish', 'worcestershire']), ('raisin', ['sulphites_dried']), ('dried cranberr', ['sulphites_dried']),
    ('crystallised ginger', ['sulphites_dried']), ('food colouring', ['carmine']), ('caramel sweets', ['caramel_sweets']), ('massaman curry paste', ['massaman_paste']),
    ('white fish', ['fish']), ('fish fillet', ['fish']), ('crispy fried onions', ['gluten', 'gluten_onions']), ('fried shallots', ['gluten', 'gluten_shallots']), (' stock', ['celery_stock']), ('spice mix', ['spice_mix']),
    ('anchov', ['fish']), ('tuna', ['fish']), ('salmon', ['fish']), ('cod ', ['fish']),
    ('prawn', ['crustaceans']), ('shrimp', ['crustaceans']), ('crab', ['crustaceans']),
    ('clam', ['molluscs']), ('mussel', ['molluscs']), ('squid', ['molluscs']),
    ('celery', ['celery']), ('mustard', ['mustard']), ('pine nut', ['pine nuts']),
    # fried rice post (8 Dec 2026): oyster sauce (oyster extract + wheat-brewed soy), kecap manis (soy, wheat), char siu
    # (soy, wheat, often sesame), kimchi (often fish sauce or shrimp), crispy chilli oil (soybeans; some peanuts or sesame),
    # curry powder (some blends hold mustard or celery)
    ('oyster sauce', ['molluscs', 'gluten', 'soy_plain']), ('kecap manis', ['soy_plain', 'gluten']),
    ('char siu', ['soy_plain', 'gluten', 'char_siu']), ('kimchi', ['kimchi']), ('chilli oil', ['soy_plain', 'chilli_oil']),
    ('curry powder', ['curry_powder']),
    # couscous post (10 Dec 2026): couscous is durum wheat (gluten, E197); dried apricots and sun-dried tomatoes are often
    # sulphited; chorizo sometimes contains milk or sulphites
    ('couscous', ['gluten']), ('bulgur', ['gluten']), ('freekeh', ['gluten']), ('semolina', ['gluten']), ('orzo', ['gluten']),
    ('dried apricot', ['sulphites_dried']), ('sun-dried tomato', ['sulphites_dried']),
    ('chorizo', ['chorizo']),
    # fried chicken post (10 Dec 2026): spice blends can hold mustard or celery; desiccated coconut is often sulphited
    ('cajun seasoning', ['spice_mix']), ('peri-peri seasoning', ['spice_mix']), ('lemon pepper', ['spice_mix']),
    ('desiccated coconut', ['sulphites_dried']),
]
# caffeine: coffee, tea and any chocolate with cocoa solids (not white chocolate or cocoa butter) - review r7 #1, r8 note
CAFFEINE = ['espresso', 'coffee', 'matcha', 'green tea', 'black tea', 'chai', 'cocoa', 'chocolate', 'choc ']
NO_CAFFEINE = ['white chocolate', 'cocoa butter']
NUTS = {'pistachio', 'almond', 'hazelnut', 'walnut', 'pecan', 'cashew', 'macadamia', 'brazil nut', 'praline'}
# not what they sound like (review r9 note): gluten-free flours, cream of tartar, butterfly pea flower
GF_FLOURS = ['cornflour', 'corn flour', 'rice flour', 'almond flour', 'coconut flour', 'buckwheat flour',
             'tapioca flour', 'potato flour', 'chickpea flour', 'gram flour', 'cornstarch']
NOT_DAIRY = ['cream of tartar', 'butterfly pea', 'butternut']
OATS_RE = re.compile(r'\boats?\b')            # oats are a gluten cereal on the UK list
# a dairy word straight after one of these words is a plant product (coconut milk, almond milk, peanut butter,
# cocoa butter); "whipped cream, toasted almonds" keeps its milk (review r7 and r8 notes)
PLANT = ['coconut', 'almond', 'oat', 'soy', 'soya', 'rice', 'peanut', 'cashew', 'pistachio', 'hazelnut', 'walnut',
         'macadamia', 'cocoa', 'shea']
PLANT_DAIRY_RE = re.compile(r'\b(' + '|'.join(PLANT) + r')\w*\s+(milk|cream|butter|yogh?urt|cheese)\b')



def names_dish(text, dish):
    """Every word of the dish name appears, plural allowed (curry -> curries; Thai curry post, 8 Dec 2026)."""
    t = text.lower()
    for w in dish.lower().split():
        stem = w[:-1] if w.endswith(('y', 's')) and len(w) > 4 else w   # curry -> curries, dressings -> dressing
        if not re.search(r'\b' + re.escape(stem), t):
            return False
    return True

def load(path):
    cap = json.loads(Path(path).read_text())
    content = json.loads((ROOT / cap['content']).read_text())
    return cap, content


def allergens(content):
    """{allergen: [flavour short names]} plus 'caffeine' and 'gelatin' from every list line of every card."""
    out = {}
    for r in content['recipes']:
        for name, *_ in r['base'] + r['sauce']:
            low = name.lower() + ' '
            for nd in NOT_DAIRY:
                low = low.replace(nd, ' ')
            hit = []                              # every rule that matches counts (peanut butter = peanuts, not milk)
            for key, tags in ALLERGEN_RULES:
                if key in low:
                    hit += [t for t in tags if t not in hit]
            if 'gluten' in hit and 'flour' in low and any(g in low for g in GF_FLOURS) and \
                    not any(k in low for k in ('biscuit', 'cookie', 'sponge', 'wafer', 'shortbread', 'graham')):
                hit.remove('gluten')
            if OATS_RE.search(low) and 'gluten' not in hit:
                hit.append('gluten')
            if 'milk' in hit and PLANT_DAIRY_RE.search(low):
                rest = PLANT_DAIRY_RE.sub(' ', low)                 # any other dairy word left keeps the milk
                if not any(key in rest for key, tags in ALLERGEN_RULES if 'milk' in tags):
                    hit.remove('milk')
            if any(c in low for c in CAFFEINE) and not any(n in low for n in NO_CAFFEINE):
                hit.append('caffeine')
            if has_alcohol(name):
                hit.append('alcohol')
            if 'gelatin' in low or 'marshmallow' in low:   # marshmallows are set with gelatin (cookie post)
                hit.append('gelatin')
            for t in hit:
                out.setdefault(t, [])
                name = r.get('caption_name', r['short'])     # same name as the flavour list (E137)
                if name not in out[t]:
                    out[t].append(name)
    return out


RENNET_NAMES = [('parmesan', 'Parmesan'), ('parmigiano', 'Parmesan'), ('pecorino', 'pecorino'),
                ('grana padano', 'Grana Padano'), ('gruyère', 'Gruyère'), ('gruyere', 'Gruyère'), ('emmental', 'Emmental'), ('swiss cheese', 'Swiss cheese')]


def rennet_cheeses(content):
    """The animal-rennet cheeses on the cards, by name, in a fixed order (the caption names them, not a stock phrase)."""
    text = ' '.join(x[0].lower() for r in content['recipes'] for x in r.get('base', []) + r.get('sauce', []))
    out = []
    for key, name in RENNET_NAMES:
        if key in text and name not in out:
            out.append(name)
    return out


def allergen_line(content):
    """The caption's allergen paragraph, written from the cards (never by hand)."""
    a = allergens(content)
    n = len(content['recipes'])
    def which(k):
        return 'every recipe' if len(a[k]) == n else ', '.join(a[k])
    parts = []
    if 'milk' in a:
        parts.append(f"milk ({which('milk')})")
    nuts = sorted(set(a) & NUTS)
    if nuts:
        parts.append('tree nuts - ' + ', '.join(f"{k} ({which(k)})" for k in nuts))
    if 'pine nuts' in a:
        parts.append(f"pine nuts ({which('pine nuts')})")
    for k in ('peanuts', 'eggs', 'gluten', 'fish', 'crustaceans', 'molluscs', 'celery', 'mustard', 'sesame'):
        if k in a:
            parts.append(f"{k} ({which(k)})")
    if 'soy' in a:
        parts.append(f"soy in most chocolate ({which('soy')})")
    soy_names = [n for n in a.get('soy_sauce', []) + a.get('soy_plain', []) if n not in a.get('soy', [])]
    if soy_names:
        parts.append(f"soy ({', '.join(dict.fromkeys(soy_names))})")
    line = 'Allergens: ' + '; '.join(parts) + '.' if parts else 'Allergens: none of the 14 main allergens listed.'
    if 'gelatin' in a:
        line += ' Contains gelatin, so not vegetarian.' if len(a['gelatin']) == n else \
            f" Gelatin in {which('gelatin')} (not vegetarian)."
    if 'rennet' in a:
        names = rennet_cheeses(content)
        verb = 'is' if len(names) == 1 else 'are'
        line += f" {' and '.join([', '.join(names[:-1]), names[-1]] if len(names) > 1 else names)} {verb} made with " \
                f"animal rennet (not vegetarian): {which('rennet')}."
    if 'gluten_onions' in a and a['gluten_onions'] == a.get('gluten'):   # biryani r1#28: name the gluten source
        line += ' The gluten is in shop-bought crispy fried onions: check their label if you avoid gluten.'
    if 'celery_stock' in a:   # Thai curry r3#1: shop-bought stock usually contains celery (UK 14)
        line += f" Shop-bought stock often contains celery ({', '.join(dict.fromkeys(a['celery_stock']))}): check the label."
    if 'pesto_nuts' in a:   # burger post: pesto has pine nuts and often cashews, and parmesan (animal rennet)
        rennet_said = 'rennet' in a and set(a['pesto_nuts']) <= set(a['rennet'])   # couscous r2#11: say it once
        line += (f" Pesto contains pine nuts (often cashews too)" + ('' if rennet_said else ' and usually Parmesan made with animal rennet')
                 + f" ({', '.join(dict.fromkeys(a['pesto_nuts']))}): check the label.")
    if 'miso_gluten' in a:   # dressings r2#9: some miso is made with barley
        line += f" Some miso is made with barley, which contains gluten ({', '.join(dict.fromkeys(a['miso_gluten']))}): check the label."
    if 'mayo_mustard' in a:   # dressing post: UK shop mayonnaise usually contains mustard
        line += f" Shop-bought mayonnaise often contains mustard ({', '.join(dict.fromkeys(a['mayo_mustard']))}): check the label."
    if 'honey' in a:          # NHS: no honey for babies under 1 (infant botulism)
        line += ' Honey is not suitable for babies under 1.'
    if 'sulphites_dried' in a:   # cookie r1#16: dried fruit and crystallised ginger are often sulphited
        txt = ' '.join(x[0].lower() for r in content['recipes'] for x in r.get('base', []) + r.get('sauce', []))
        kinds = [k for k, w in (('Dried fruit', 'raisin|sultana|apricot|cranberr|date'), ('sun-dried tomatoes', 'sun-dried tomato'), ('desiccated coconut', 'desiccated coconut'),
                 ('crystallised ginger', 'crystallised ginger')) if re.search(w, txt)]
        kinds = kinds or ['Dried fruit']
        names = kinds[0] if len(kinds) == 1 else ', '.join(kinds[:-1]) + ' and ' + kinds[-1]
        names = names[0].upper() + names[1:]
        line += f" {names} can contain sulphites ({', '.join(dict.fromkeys(a['sulphites_dried']))}): check the label."
    if 'carmine' in a:
        line += f" Some red food colourings use carmine (cochineal), which is not vegetarian ({', '.join(dict.fromkeys(a['carmine']))}): check the label."
    if 'caramel_sweets' in a:
        line += f" Caramel sweets can contain soy or gelatin ({', '.join(dict.fromkeys(a['caramel_sweets']))}): check the label."
    if 'speculoos' in a:   # cookie post: speculoos spread and biscuits often contain soy flour or soy lecithin
        line += f" Speculoos spread and biscuits can contain soy ({', '.join(dict.fromkeys(a['speculoos']))}): check the label."
    if 'gluten_shallots' in a:   # Thai curry r2#1: shop-bought crispy shallots are often coated in wheat flour
        line += ' Shop-bought crispy fried shallots are often coated in wheat flour: check their label.'
    if 'panang' in a or 'massaman_paste' in a:   # r2#17: both pastes often contain peanuts
        kinds = [k for k, key in (('Panang', 'panang'), ('massaman', 'massaman_paste')) if key in a]
        line += f" {' and '.join(kinds)} paste{'s' if len(kinds) > 1 else ''} often contain{'' if len(kinds) > 1 else 's'} peanuts: check the label."
    if 'curry_paste' in a:
        line += ' Thai curry pastes often contain shrimp paste (crustaceans) and some contain fish: check the label.'
    if 'char_siu' in a:
        line += f" Shop-bought char siu often contains sesame too ({', '.join(dict.fromkeys(a['char_siu']))}): check the label."
    if 'kimchi' in a:
        line += f" Kimchi often contains fish sauce or shrimp, so fish and crustaceans ({', '.join(dict.fromkeys(a['kimchi']))}): check the label."
    if 'chilli_oil' in a:
        line += f" Some crispy chilli oils contain peanuts or sesame ({', '.join(dict.fromkeys(a['chilli_oil']))}): check the label."
    if 'chorizo' in a:
        line += f" Some chorizo contains milk or sulphites ({', '.join(dict.fromkeys(a['chorizo']))}): check the label."
    if 'curry_powder' in a:
        line += f" Curry powder can contain mustard or celery ({', '.join(dict.fromkeys(a['curry_powder']))}): check the label."
    if 'spice_mix' in a:
        line += f" Shop-bought spice mixes can contain mustard or celery ({', '.join(dict.fromkeys(a['spice_mix']))}): check the label."
    if 'rennet_often' in a:   # dressing r1#19: name each such cheese on the cards
        text = ' '.join(x[0].lower() for r in content['recipes'] for x in r.get('base', []) + r.get('sauce', []))
        cheeses = [n for k, n in (('feta', 'Feta'), ('blue cheese', 'Blue cheese'), ("goat's cheese", "Goat's cheese"), ('halloumi', 'Halloumi')) if k in text]
        rest = [n.lower() for n in cheeses[1:]]
        names = cheeses[0] if not rest else cheeses[0] + (', ' + ', '.join(rest[:-1]) if len(rest) > 1 else '') + ' and ' + rest[-1]
        verb = 'is' if len(cheeses) == 1 else 'are'
        line += f" {names} {verb} often made with animal rennet too; vegetarians check the label: {which('rennet_often')}."
    if 'sulphites_vinegar' in a:   # dressing r1#19
        text = ' '.join(x[0].lower() for r in content['recipes'] for x in r.get('base', []) + r.get('sauce', []))
        kinds = [lab for key, lab in (('wine vinegar', 'wine vinegars'), ('balsamic', 'balsamic'), ('mustard', 'mustard'),
                                      ('gherkin', 'gherkins'), ('pickle', 'pickles'), ('roasted red pepper', 'jarred peppers')) if key in text]
        names = kinds[0].capitalize() if len(kinds) == 1 else ', '.join(kinds[:-1]).capitalize() + ' and ' + kinds[-1]
        line += f" {names} can contain sulphites ({', '.join(dict.fromkeys(a['sulphites_vinegar']))}): check the label."   # burgers r2#15: name only what the cards use
    if 'alcohol' in a:
        line += f" Alcohol: {which('alcohol')}."
    if 'caffeine' in a:
        line += f" Caffeine: {which('caffeine')}."
    return line + ' Check the labels of branded ingredients.'


def flavour_list(content):
    return '\n'.join(f"{i}. {r.get('caption_name', r['short'])}" for i, r in enumerate(content['recipes'], 1))


def caption_text(cap, content):
    blocks = [cap['hook'], cap['intro'], cap.get('flavours_heading', 'The flavours:') + '\n' + flavour_list(content)]
    if cap.get('tips'):
        blocks.append(cap.get('tips_heading', 'How to get it right:') + '\n' + '\n'.join(f'• {t}' for t in cap['tips']))
    blocks += [cap['save'], cap['question'], allergen_line(content)]
    if cap.get('ai_note'):
        blocks.append(cap['ai_note'])
    blocks.append(' '.join(cap['hashtags']))
    return '\n\n'.join(blocks)


def slides(content):
    d = ROOT / 'slides' / content['dish'].lower().replace(' ', '')
    return sorted(p.name for p in d.glob('[0-9][0-9]_*.png'))


def check(cap, content):
    """(fails, warns) with catalogue ids in the messages."""
    fails, warns = [], []
    text = caption_text(cap, content)
    dish = content['dish'].lower()
    if len(text) > CAPTION_MAX:
        fails.append(f'E104 caption {len(text)} characters (max {CAPTION_MAX})')
    if len(cap['hook']) > HOOK_MAX:
        fails.append(f"E105 hook {len(cap['hook'])} characters - only about {HOOK_MAX} show before 'more'")
    if not names_dish(cap['hook'], dish):
        fails.append(f"E105 hook does not name the dish '{content['dish']}' (people search for it)")
    for t in cap.get('tips', []):              # E160: the same pregnancy rule as the cards (tools/validate.py)
        low = t.lower()
        if 'pregnan' in low and 'cheese' in low and 'pasteuri' not in low:
            fails.append(f'E160 pregnancy advice for a cheese must say pasteurised: {t[:60]!r}')
        if 'pregnan' in low and re.search(r'smoked|salmon|cured|gravlax', low) and 'steaming' not in low:
            fails.append(f'E160 pregnancy advice for smoked or cured fish must say heat until steaming hot: {t[:60]!r}')
    # E171: cooked rice on any card -> the caption carries the leftover-rice safety line (Thai curry r1#8, rule 4.3)
    if any(re.search(r'\brice\b', x[0].lower()) and 'vinegar' not in x[0].lower() and 'paper' not in x[0].lower()
           for r in content['recipes'] for x in r.get('base', []) + r.get('sauce', [])):
        tips = ' '.join(cap.get('tips', [])).lower()
        if not ('chill' in tips and 'reheat' in tips):
            fails.append('E171 cooked rice on the cards: add a leftover-rice tip (chill within 1 hour, reheat once until steaming hot)')
    # E191: fried rice reheats cooked rice, so leftovers must not be reheated again (friedrice r1#3)
    if 'fried rice' in content['dish'].lower():
        tips = ' '.join(cap.get('tips', [])).lower()
        left = ' '.join(t.lower() for t in cap.get('tips', []) if 'leftover' in t.lower())
        if not (left and re.search(r"(don't|do not|never) reheat (them|it) again", left) and '24 hours' in left):
            fails.append('E191 fried rice: add a tip - serve straight away; chill leftovers within 1 hour, do not reheat them again')
    tags = re.findall(r'#\w+', text)
    if len(tags) > HASHTAG_MAX:
        fails.append(f'E102 {len(tags)} hashtags (Instagram allows {HASHTAG_MAX})')
    for t in cap['hashtags']:
        if not re.fullmatch(r'#[a-z0-9]+', t):
            fails.append(f'E102 hashtag {t!r}: lower-case letters and digits only')
    if len(set(cap['hashtags'])) != len(cap['hashtags']):
        fails.append('E102 a hashtag is repeated')
    slug = '#' + re.sub(r'[^a-z0-9]', '', dish)
    stem = slug[:-1] if slug.endswith('s') and len(slug) > 5 else slug   # plural dish: #cookierecipe counts (cookie post)
    if not any(t.startswith(stem) and t not in (slug, stem) for t in cap['hashtags']):
        warns.append(f'E102 no dish + recipe-kind hashtag (e.g. {slug}recipe) - two generic tags waste one of the five')
    names = slides(content)
    alt = cap.get('alt_text', {})
    for s in names:
        a = alt.get(s, '').strip()
        if not a:
            fails.append(f'E103 no alt text for {s}')
            continue
        if len(a) > ALT_MAX:
            fails.append(f'E103 alt text for {s} is {len(a)} characters (keep to {ALT_MAX})')
        if not names_dish(a, dish):
            fails.append(f"E103 alt text for {s} does not name the dish ('{content['dish']}')")
    for k in alt:
        if k not in names:
            fails.append(f'E103 alt text for a slide that does not exist: {k}')
    meta = content.get('cover', {}).get('meta', [])
    times = [m['main'] for m in meta if re.search(r'\d', m.get('main', '')) and 'recipe' not in m.get('main', '').lower()]
    cover_alt = alt.get(names[0], '') if names else ''
    if times and not all(t.lower() in cover_alt.lower() for t in times):
        warns.append(f"E103 cover alt text leaves out the cover's time ({', '.join(times)}) - no other text gives it")
    cards = names[1:1 + len(content['recipes'])]
    for s, r in zip(cards, content['recipes']):
        a = alt.get(s, '').lower()
        words = [w for w in re.findall(r'[a-z]+', r['short'].lower()) if len(w) > 3]
        if a and words and not any(w in a for w in words):
            fails.append(f"E103 alt text for {s} does not name its flavour ('{r['short']}')")
        if a and 'recipe card' not in a:
            warns.append(f"E103 alt text for {s} does not say it is a recipe card (screen-reader users miss the text)")
    low = text.lower()
    for b in BANNED:
        if b in low:
            fails.append(f"E106 claim the post cannot back: '{b}'")
    if 'save' not in cap['save'].lower() or not re.search(r'\b(send|share)\b', cap['save'].lower()):
        fails.append('E107 the save line must ask people to save AND to send or share (saves and sends drive reach)')
    if '?' not in cap['question']:
        fails.append('E107 the question line has no question')
    if 'gelatin' in allergens(content) and 'not vegetarian' not in low:
        fails.append('E100 gelatin in the recipes but the caption does not say "not vegetarian"')
    return fails, warns


HF_POSTS = 'Hugging Face dataset Greattests/qrl-exp0070-job, folder recipe/posts'


def posting_md(cap, content):
    names = slides(content)
    slug = content['dish'].lower().replace(' ', '')
    rs = content['recipes']
    cards = '; '.join(f"{r['n']} {' '.join(r['title'])}" for r in rs)
    order = (f"the cover (big \"{content['cover']['number']} {content['cover']['title']}\"), then the recipe cards by "
             f"the big number printed at the top of each - {cards} - then the closing slide "
             f"(\"{content['closing']['heading']}\"). If a square thumbnail hides the number, tap it to see it full size")
    return '\n'.join([
        f"# Posting checklist: {content['series']}", '',
        # slide counts come from the slides on disk, never typed (E109: the omelette post has 14, not 12)
        f'Post from the Instagram app: the official API cannot publish {'an' if str(len(names)).startswith(('8', '11', '18')) else 'a'} {len(names)}-slide 3:4 carousel (max 10 items, 4:5).', '',
        f"0. Save the {len(names)} slide PNGs to the phone's gallery (from the chat's file cards, or the "
        f"{HF_POSTS}/{slug}/, which also holds caption.txt, alt_text.txt and this file).",
        f"1. Tap + -> Post -> the select-multiple icon, then tap the slides in this order, going by what each one "
        f"shows (the picker shows pictures, not file names): {order}. Instagram numbers your picks 1-{len(names)}. "
        "Before Next, check the preview is 3:4, not cropped (tap the expand icon if it shows 4:5 or square): a 4:5 "
        "crop cuts the header line and the @ handle.",
        '2. Caption: paste the whole of caption.txt (it already holds the 5 hashtags and the allergen line).',
        '3. Advanced settings (called "More options" in some app versions) -> Accessibility -> Write alt text. The '
        'screen shows your pictures in pick order: paste "Pick 1" text into the 1st (the cover), "Pick 2" into the 2nd '
        f'(card 01) ... "Pick {len(names)}" into the last (the closing slide). Paste only the text line under each "Pick" line, '
        'not the file name.',
        '4. **AI label: ON.** On the last screen before Share (or under Advanced settings / More options, depending on the app '
        'version) turn on the AI label ("Add AI label" / "Label as made with AI"). Check it is on before you tap '
        'Share - required for photorealistic AI images (E101).',
        '5. Optional: location; music only from Meta\'s Sound Collection (business accounts), kept quiet.',
        '6. Share. Then reply to early comments.',
        '7. Record the post link and date in HANDOVER.md; insights after 48 hours (saves, shares, reach).', ''])


def pick_labels(content):
    """What each pick shows, in posting order: cover, card 01-N by printed title, closing slide."""
    names = slides(content)
    labels = [f"cover ({content['cover']['number']} {content['cover']['title']})"]
    labels += [f"card {r['n']} {' '.join(r['title'])}" for r in content['recipes']]
    labels += ['closing slide']
    return list(zip(names, labels))


def alt_text_file(cap, content):
    """alt_text.txt in pick order: "Pick N - what the slide shows (file)", then the text to paste (E103, review r9)."""
    return '\n'.join(f'Pick {i} - {label} ({s})\n{cap["alt_text"][s]}\n'
                      for i, (s, label) in enumerate(pick_labels(content), 1))


def main(argv):
    if len(argv) < 2 or argv[0] not in ('check', 'export'):
        print(__doc__)
        return 2
    cap, content = load(argv[1])
    fails, warns = check(cap, content)
    for f in fails:
        print('FAIL', f)
    for w in warns:
        print('WARN', w)
    text = caption_text(cap, content)
    ntags, nalt, nhook = len(re.findall(r'#\w+', text)), len(cap.get('alt_text', {})), len(cap['hook'])
    print(f'{len(fails)} FAIL, {len(warns)} WARN; caption {len(text)} characters, hook {nhook}, {ntags} hashtags, '
          f'{nalt} alt texts')
    if argv[0] == 'export' and not fails:
        d = ROOT / 'slides' / content['dish'].lower().replace(' ', '')
        (d / 'caption.txt').write_text(text + '\n')
        (d / 'alt_text.txt').write_text(alt_text_file(cap, content))
        (d / 'POSTING.md').write_text(posting_md(cap, content))
        print(f'wrote {d.relative_to(ROOT)}/caption.txt, alt_text.txt, POSTING.md')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
