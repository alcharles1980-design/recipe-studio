"""Tests for the post checks: the checker must pass a good post and catch every known fault.

  python -m pytest -q tests/
"""
import copy
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import us_measures  # noqa: E402
import validate  # noqa: E402

GOOD = json.loads((ROOT / 'content' / 'pannacotta.json').read_text())


def run(content, tmp_path):
    p = tmp_path / 'post.json'
    p.write_text(json.dumps(content, ensure_ascii=False))
    validate.out = {'FAIL': [], 'WARN': [], 'OK': []}
    validate.check(p)
    return validate.out


def broken(fn):
    c = copy.deepcopy(GOOD)
    fn(c)
    return c


def test_good_post_passes(tmp_path):
    assert run(GOOD, tmp_path)['FAIL'] == []


# Each case: (error id in skill/errors.yaml, fault, how to break the good post, text the check must print).
# tools/errors.py check requires a case here for every `check: auto` error, so `auto` is always proven.
CATCHES = [
    ('E24', 'missing US measure', lambda c: c['recipes'][0]['base'].__setitem__(0, c['recipes'][0]['base'][0][:2]), 'no US measure'),
    ('E28', '°C without °F', lambda c: c['recipes'][2]['method'].__setitem__(1, 'Heat the cream to 80 °C.'), '°F'),
    ('E26', 'grams in a tip without US', lambda c: c['recipes'][1]['notes'].__setitem__(0, 'Use 40 g less sugar.'), 'grams without a US'),
    ('E02', 'raw enzyme fruit', lambda c: (c['recipes'][5]['base'].__setitem__(3, ['Pineapple purée', '200 g', '¾ cup + 1 tbsp']),
                                    c['recipes'][5]['notes'].__setitem__(0, 'Use ripe fruit.')), 'pineapple'),
    ('E54', 'four method steps', lambda c: c['recipes'][3]['method'].pop(), 'must be 5'),
    ('E55', 'two tips', lambda c: c['recipes'][3]['notes'].pop(), 'must be 3'),
    ('E97', 'repeated tagline', lambda c: c['recipes'][4].__setitem__('tagline', c['recipes'][3]['tagline']), 'repeated'),
    ('E29', 'bad quantity format', lambda c: c['recipes'][0]['base'][1].__setitem__(1, '200g milk'), 'quantity format'),
    ('E20', 'gelatin far too low', lambda c: c['recipes'][0]['base'][4].__setitem__(1, '3 g'), 'gelatin'),
    ('E91', 'missing photo', lambda c: c['recipes'][0].__setitem__('photo', 'nope.jpg'), 'photo not found'),
    ('E92', 'cover count wrong', lambda c: c['cover'].__setitem__('number', '9'), 'recipes'),
    ('E40', 'hot caramel, no warning', lambda c: (c['recipes'][0]['method'].__setitem__(4, 'For the sauce, cook the sugar to amber, then whisk in the cream.'),
                                          c['recipes'][0]['notes'].__setitem__(1, 'Snap the shards once set.')), 'caramel'),
    ('E17', 'seven base lines', lambda c: c['recipes'][0]['base'].append(['Salt', '1 g', '¼ tsp']), 'max 6'),
    ('E03', 'no ratio rules for the dish', lambda c: c.__setitem__('dish', 'Tiramisu'), 'no ratio rules'),
    ('E58', 'an egg dish cooked only "until set"',
     lambda c: (c['recipes'][0]['base'].append(['Large eggs', '3', '3']),
                c['recipes'][0]['method'].__setitem__(3, 'Cook the eggs until set.')), 'raw egg'),
    ('E160', 'a pregnancy cheese claim without pasteurised',
     lambda c: c['recipes'][0]['notes'].__setitem__(0, "Rindless goat's cheese is safe in pregnancy."), 'must say pasteurised'),
    ('E160', 'hot-smoked salmon as the pregnancy fix',
     lambda c: c['recipes'][0]['notes'].__setitem__(0, 'Pregnant? Use hot-smoked salmon (NHS advice).'), 'steaming hot'),
    ('E163', 'raw fish with only "until cooked"',
     lambda c: (c['recipes'][0]['base'].append(['White fish fillets', '400 g', '14 oz']),
                c['recipes'][0]['method'].__setitem__(3, 'Steam on low 20 minutes, until cooked.')), 'doneness cue'),
    ('E163', 'raw chicken with no doneness cue',
     lambda c: c['recipes'][0]['base'].append(['Chicken thighs, boneless', '500 g', '1 lb 2 oz']), 'doneness cue'),
    ('E58', 'raw egg', lambda c: (c['recipes'][0]['base'].__setitem__(3, ['Egg yolks (large)', '2', '2']),
                                  c['recipes'][0]['method'].__setitem__(2, 'Off the heat, whisk in the egg yolks and gelatin until dissolved. Strain.')), 'raw egg'),
    ('E130', 'a mousse card with nothing to set it', lambda c: (c.__setitem__('dish', 'Mousse'),
        c['recipes'][0]['base'].__setitem__(4, ['Whole milk', '30 g', '2 tbsp']), c['recipes'][0].pop('set_note', None)), 'nothing sets'),
    ('E42', 'purée into hot base', lambda c: c['recipes'][5]['method'].__setitem__(2, 'Off the heat, stir in the gelatin, then whisk in the purée. Strain.'), 'no cooling'),
]


@pytest.mark.parametrize('eid, fault, change, expect', CATCHES)
def test_checker_catches(eid, fault, change, expect, tmp_path):
    fails = run(broken(change), tmp_path)['FAIL']
    assert any(expect in f for f in fails), f'{fault}: not caught; FAIL lines were {fails}'


WARNS = [
    ('E147', "a lone 'l' for litres", lambda c: c['recipes'][0]['notes'].__setitem__(0, 'Use 2 l of water for the bath.'), "write 'litres'"),
    ('E140', 'a cooled base folded into cream with no doneness cue',
     lambda c: (c['recipes'][0]['method'].__setitem__(2, 'Off the heat, stir in the gelatin; cool 15 minutes.'),
                c['recipes'][0]['method'].__setitem__(3, 'Fold into the whipped cream; fill 6 glasses; chill 4 hours.')), 'until just warm'),
    ('E135', 'a US measure far from its spoon', lambda c: c['recipes'][0]['sauce'][3].__setitem__(1, '1 g'), 'converts within 10%'),
    ('E139', 'a whole cherry on top with no word on its stone',
     lambda c: c['recipes'][1]['sauce'].append(['Fresh cherries, stems on', 'to finish', 'to finish']), 'keeps its stone'),
    ('E43', 'cool with no time', lambda c: c['recipes'][2]['method'].__setitem__(4, 'For the sauce, whisk the paste and milk; cool.'), 'no time'),
    ('E45', 'no Do not boil', lambda c: c['recipes'][2]['method'].__setitem__(1, 'Heat the cream, milk and sugar to 80–85 °C (176–185 °F).'), 'Do not boil'),
    ('E11', 'two names', lambda c: c['recipes'][1]['sauce'][1].__setitem__(0, 'Heavy cream'), 'several names'),
    ('E21', 'portion too big', lambda c: c['recipes'][0]['base'][1].__setitem__(1, '320 g'), 'portion'),
    ('E41', 'warm with no cue', lambda c: c['recipes'][0]['method'].__setitem__(4, 'For the sauce, cook the sugar to amber; slowly whisk in the warm cream; cool 15 minutes.'), 'heating cue'),
    ('E44', 'hot sauce, no cooling', lambda c: c['recipes'][8]['method'].__setitem__(4, 'For the sauce, warm the pulp and sugar until the sugar dissolves.'), 'cooling time'),
    # round 3 (7 Dec 2026)
    ('E44', 'cooling before the last addition', lambda c: c['recipes'][6]['method'].__setitem__(4, 'For the sauce, simmer the sugar and water 1 minute, cool 5 minutes, whisk in the matcha.'), 'cooling time'),
    ('E41', 'cold liquid into caramel', lambda c: c['recipes'][3]['method'].__setitem__(4, 'For the sauce, cook the sugar to amber; slowly whisk in the espresso and cream; cool 15 minutes.'), 'heating cue'),
    ('E12', 'vanilla pod vs bean', lambda c: c['recipes'][0]['method'].__setitem__(1, 'Heat the cream, milk, sugar, vanilla pod and scraped seeds to 80–85 °C (176–185 °F). Do not boil.'), 'two names'),
    ('E13', 'sieved in tip, not in list', lambda c: (c['recipes'][9]['base'][3].__setitem__(0, 'Blueberry purée'),
                                              c['recipes'][9]['notes'].__setitem__(1, 'Sieve the purée well so the cream stays smooth.')), 'sieved'),
    # round 5 (7 Dec 2026)
    ('E19', 'too little fruit for the purée', lambda c: c['recipes'][7]['notes'].__setitem__(0, 'Blend 180 g (1½ cups) raspberries, fresh or frozen; sieve for the purée.'), 'sieved purée'),
    ('E27', 'US amount in a tip differs from the tool', lambda c: c['recipes'][7]['notes'].__setitem__(0, 'Blend 220 g (2 cups) raspberries, fresh or frozen; sieve for the purée.'), 'US amount in text'),
    ('E14', 'same word starts two garnish lines', lambda c: c['recipes'][9]['sauce'][3].__setitem__(0, 'Blueberries, mint'), 'starts two lines'),
    ('E18', 'sieved purée with no fruit amount', lambda c: c['recipes'][7]['notes'].__setitem__(0, 'Frozen raspberries work well for both the purée and the coulis.'), 'how much fruit'),
    ('E95', 'tagline repeats a word', lambda c: c['recipes'][4].__setitem__('tagline', 'Tropical coconut with toasted coconut and lime.'), 'repeats the word'),
    # rules that had no test before the catalogue (7 Dec 2026)
    ('E10', 'no garnish at all', lambda c: (c['recipes'][1]['sauce'].pop(), c['recipes'][1]['notes'].__setitem__(1, 'Use a good bar of chocolate.')), 'no garnish'),
    ('E22', 'bloom water not 5x gelatin', lambda c: c['recipes'][0]['base'][5].__setitem__(1, '20 g'), 'bloom water'),
    ('E23', 'sugar too high', lambda c: c['recipes'][0]['base'][2].__setitem__(1, '140 g'), 'sugar'),
    ('E25', 'US measure changed by hand', lambda c: c['recipes'][0]['base'][0].__setitem__(2, '2 cups'), 'tool gives'),
    ('E16', 'base item never used', lambda c: c['recipes'][2]['base'].insert(3, ['Almond extract', '2 g', '½ tsp']), 'not mentioned'),
    ('E50', 'method never says 6', lambda c: c['recipes'][0]['method'].__setitem__(3, 'Pour into lightly oiled 120 ml (½ cup) moulds. Chill for 6 hours or overnight.'), 'never says 6'),
    ('E54', 'step too long', lambda c: c['recipes'][0]['method'].__setitem__(0, 'Bloom the gelatin in the cold water for 10 minutes, stirring once or twice so that no dry lumps of powder are left.'), 'chars'),
    ('E55', 'same tip on two cards', lambda c: c['recipes'][1]['notes'].__setitem__(0, c['recipes'][0]['notes'][0]), 'same tip on cards'),
    ('E13', 'sieve for the purée, not in list', lambda c: c['recipes'][7]['base'][3].__setitem__(0, 'Raspberry purée'), 'sieved'),
    # audit (7 Dec 2026)
    ('E89', 'tagline too long', lambda c: c['recipes'][0].__setitem__('tagline', 'Silky vanilla bean cream in a deep, glossy pool of salted caramel.'), 'tagline'),
    ('E41', 'hot cream with no heating step', lambda c: c['recipes'][1]['method'].__setitem__(4, 'For the sauce, pour the hot cream over the chopped chocolate; stir until glossy, then cool 10 minutes.'), 'heating cue'),
    ('E59', 'alcohol with no note', lambda c: (c['recipes'][3]['base'].__setitem__(3, ['Coffee liqueur', '60 g', '¼ cup']),
                                               c['recipes'][3]['method'].__setitem__(2, 'Off the heat, add the coffee liqueur and gelatin; stir until dissolved. Strain.')), 'alcohol'),
]


@pytest.mark.parametrize('eid, fault, change, expect', WARNS)
def test_checker_warns(eid, fault, change, expect, tmp_path):
    warns = run(broken(change), tmp_path)['WARN']
    assert any(expect in w for w in warns), f'{fault}: not warned; WARN lines were {warns}'


@pytest.mark.parametrize('name, uk, us', [
    ('Heavy cream (35%)', '400 g', '1⅔ cups'),
    ('Whole milk', '200 g', '¾ cup + 1 tbsp'),
    ('Sugar', '100 g', '½ cup'),
    ('Gelatin (200 bloom)', '9 g', '1 tbsp'),
    ('Cold water', '45 g', '3 tbsp'),
    ('Dark chocolate (70%)', '100 g', '3½ oz'),
    ('Espresso, hot', '60 g', '¼ cup'),
    ('Vanilla bean, split', '1', '1'),
    ('Lime zest', 'to finish', 'to finish'),
    # E158: a density key matches at the start of a word - 'salt' must not catch 'Unsalted butter'
    ('Unsalted butter', '10 g', '2 tsp'),
    ('Unsalted butter', '15 g', '1 tbsp'),
    ('Fine salt', '1.5 g', '¼ tsp'),
    ('Ground turmeric', '0.75 g', '¼ tsp'),
])
def test_us_measures(name, uk, us):
    assert us_measures.us_measure(name, uk)[0] == us


def test_every_us_conversion_close():
    for r in GOOD['recipes']:
        for item in r['base'] + r['sauce']:
            us, err = us_measures.us_measure(item[0], item[1])
            assert err <= 0.08, f'{item[0]} {item[1]} -> {us} off by {err:.0%}'


def test_unknown_ingredient_has_no_silent_conversion():
    """E32"""
    with pytest.raises(KeyError):
        us_measures.us_measure('Saffron threads', '1 g')


def test_precheck_fails_an_unaccepted_warning():
    """E93"""
    sys.path.insert(0, str(ROOT / 'tools'))
    from precheck import unaccepted
    warns = ['content: card 02: gelatin 0.91% of base', 'content: card 05: tagline repeats the word', 'render: note']
    acc = [{'match': 'card 02: gelatin 0.91%', 'why': 'chocolate firms the set'}]
    assert unaccepted(warns, acc) == ['content: card 05: tagline repeats the word', 'render: note']   # E154: render too


def test_fill_leaves_an_unchanged_file_alone(tmp_path):
    """E128: fill must not rewrite (and re-hash) a content file whose data did not change."""
    p = tmp_path / 'post.json'
    text = json.dumps(GOOD, ensure_ascii=False, indent=4)
    p.write_text(text)
    us_measures.fill(p)
    assert p.read_text() == text


def test_alcohol_is_matched_as_a_whole_word():
    """E59 (review r8 note): "rum" must not fire on "crumbs", "gin" on "ginger", "port" on "portion"."""
    assert validate.has_alcohol('Dark rum') and validate.has_alcohol('Kirsch') and validate.has_alcohol('Marsala wine')
    assert not validate.has_alcohol('Biscuit crumbs') and not validate.has_alcohol('Ginger, grated')
    assert not validate.has_alcohol('Portion of cream')
    # review r9 notes: plurals, accents, apostrophes; biscuits named after a drink
    for n in ('Coffee liqueurs', 'Red wines', 'Kahlúa', "Bailey's"):
        assert validate.has_alcohol(n), n
    assert not validate.has_alcohol('Brandy snaps')


def test_vanilla_extract_does_not_skip_the_scan():   # E138
    sys.path.insert(0, str(ROOT / 'tools'))
    from photo_check import skips_scan
    assert skips_scan({'base': [['Vanilla bean, split', '1', '1']]})
    assert skips_scan({'base': [['Vanilla bean paste', '5 g', '1 tsp']]})
    assert not skips_scan({'base': [['Vanilla extract', '4 g', '1 tsp']]})


def test_despeckle_removes_dots_and_keeps_an_edge():   # E132 (retouch aid)
    import cv2
    import numpy as np
    sys.path.insert(0, str(ROOT / 'tools'))
    from retouch import despeckle_mask, retouch
    img = np.full((300, 300, 3), (120, 190, 235), np.uint8)          # smooth mango-coloured area (BGR)
    img[:, 200:] = (240, 240, 240)                                    # a hard edge (glass)
    dots = [(40, 40), (90, 120), (150, 60), (60, 220), (170, 170)]
    for x, y in dots:
        cv2.circle(img, (x, y), 1, (60, 90, 120), -1)
    mask, _ = despeckle_mask(img, (0, 0, 300, 300), 10)
    out, _, _ = retouch(img, extra_mask=mask)
    for x, y in dots:
        assert abs(int(out[y, x, 1]) - 190) < 15
    assert (mask[:, 195:205] == 0).all()                              # the edge is not touched


def test_spaghetti_rules_check_the_pasta():   # E03: the spaghetti dish brief's rules (pasta per person, salt)
    import json, subprocess, tempfile
    c = json.loads((ROOT / 'content' / 'spaghetti.json').read_text())
    c['recipes'][0]['sauce'][0][1] = '250 g'           # 62 g a person
    c['recipes'][1]['sauce'][1][1] = '40 g'            # too much salt
    c['recipes'][2]['sauce'] = [x for x in c['recipes'][2]['sauce'] if not x[0].startswith('Spaghetti')]
    with tempfile.NamedTemporaryFile('w', suffix='.json', dir=ROOT / 'content', delete=False) as f:
        json.dump(c, f, ensure_ascii=False)
    try:
        out = subprocess.run([sys.executable, str(ROOT / 'tools' / 'validate.py'), f.name], capture_output=True, text=True).stdout
    finally:
        Path(f.name).unlink()
    assert 'pasta 62 g a person' in out and 'pasta-water salt 40 g' in out and 'no weighed pasta line' in out


def test_render_warning_fails_unless_accepted():   # E154
    sys.path.insert(0, str(ROOT / 'tools'))
    from precheck import unaccepted
    w = ['render: 08_cacio | shrunk box text x1: Method']
    assert unaccepted(w, []) == w
    assert unaccepted(w, [{'match': '08_cacio | shrunk', 'why': 'test'}]) == []


def test_no_liquid_egg_counts_as_cooked():   # E58 / D29: the visible doneness cue for omelettes
    import json, subprocess, tempfile
    c = json.loads((ROOT / 'content' / 'pannacotta.json').read_text())
    c['recipes'][0]['base'].append(['Large eggs', '3', '3'])
    c['recipes'][0]['method'][3] = 'Cook the eggs until just set, with no liquid egg left.'
    with tempfile.NamedTemporaryFile('w', suffix='.json', dir=ROOT / 'content', delete=False) as f:
        json.dump(c, f, ensure_ascii=False)
    try:
        out = subprocess.run([sys.executable, str(ROOT / 'tools' / 'validate.py'), f.name], capture_output=True, text=True).stdout
    finally:
        Path(f.name).unlink()
    assert 'raw egg' not in out


def test_a_us_gloss_is_not_a_second_name():   # E149 vs E12: "coriander (cilantro)" gives the US name once
    import json, subprocess, tempfile
    c = json.loads((ROOT / 'content' / 'omelette.json').read_text())
    with tempfile.NamedTemporaryFile('w', suffix='.json', dir=ROOT / 'content', delete=False) as f:
        json.dump(c, f, ensure_ascii=False)
    try:
        out = subprocess.run([sys.executable, str(ROOT / 'tools' / 'validate.py'), f.name], capture_output=True, text=True).stdout
    finally:
        Path(f.name).unlink()
    assert "text says 'cilantro'" not in out
