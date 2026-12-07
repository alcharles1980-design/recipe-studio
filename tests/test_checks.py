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


@pytest.mark.parametrize('fault, change, expect', [
    ('missing US measure', lambda c: c['recipes'][0]['base'].__setitem__(0, c['recipes'][0]['base'][0][:2]), 'no US measure'),
    ('°C without °F', lambda c: c['recipes'][2]['method'].__setitem__(1, 'Heat the cream to 80 °C.'), '°F'),
    ('grams in a tip without US', lambda c: c['recipes'][1]['notes'].__setitem__(0, 'Use 40 g less sugar.'), 'grams without a US'),
    ('raw enzyme fruit', lambda c: (c['recipes'][5]['base'].__setitem__(3, ['Pineapple purée', '200 g', '¾ cup + 1 tbsp']),
                                    c['recipes'][5]['notes'].__setitem__(0, 'Use ripe fruit.')), 'pineapple'),
    ('four method steps', lambda c: c['recipes'][3]['method'].pop(), 'must be 5'),
    ('two tips', lambda c: c['recipes'][3]['notes'].pop(), 'must be 3'),
    ('repeated tagline', lambda c: c['recipes'][4].__setitem__('tagline', c['recipes'][3]['tagline']), 'repeated'),
    ('bad quantity format', lambda c: c['recipes'][0]['base'][1].__setitem__(1, '200g milk'), 'quantity format'),
    ('gelatin far too low', lambda c: c['recipes'][0]['base'][4].__setitem__(1, '3 g'), 'gelatin'),
    ('missing photo', lambda c: c['recipes'][0].__setitem__('photo', 'nope.jpg'), 'photo not found'),
    ('cover count wrong', lambda c: c['cover'].__setitem__('number', '9'), 'recipes'),
    ('hot caramel, no warning', lambda c: (c['recipes'][0]['method'].__setitem__(4, 'For the sauce, cook the sugar to amber, then whisk in the cream.'),
                                          c['recipes'][0]['notes'].__setitem__(1, 'Snap the shards once set.')), 'caramel'),
    ('seven base lines', lambda c: c['recipes'][0]['base'].append(['Salt', '1 g', '¼ tsp']), 'max 6'),
    ('purée into hot base', lambda c: c['recipes'][5]['method'].__setitem__(2, 'Off the heat, stir in the gelatin, then whisk in the purée. Strain.'), 'no cooling'),
])
def test_checker_catches(fault, change, expect, tmp_path):
    fails = run(broken(change), tmp_path)['FAIL']
    assert any(expect in f for f in fails), f'{fault}: not caught; FAIL lines were {fails}'


@pytest.mark.parametrize('fault, change, expect', [
    ('cool with no time', lambda c: c['recipes'][2]['method'].__setitem__(4, 'For the sauce, whisk the paste and milk; cool.'), 'no time'),
    ('no Do not boil', lambda c: c['recipes'][2]['method'].__setitem__(1, 'Heat the cream, milk and sugar to 80–85 °C (176–185 °F).'), 'Do not boil'),
    ('two names', lambda c: c['recipes'][1]['sauce'][1].__setitem__(0, 'Heavy cream'), 'several names'),
    ('portion too big', lambda c: c['recipes'][0]['base'][1].__setitem__(1, '320 g'), 'portion'),
    ('warm with no cue', lambda c: c['recipes'][0]['method'].__setitem__(4, 'For the sauce, cook the sugar to amber; slowly whisk in the warm cream; cool 15 minutes.'), 'heating cue'),
    ('hot sauce, no cooling', lambda c: c['recipes'][8]['method'].__setitem__(4, 'For the sauce, warm the pulp and sugar until the sugar dissolves.'), 'cooling time'),
    # round 3 (7 Dec 2026)
    ('cooling before the last addition', lambda c: c['recipes'][6]['method'].__setitem__(4, 'For the sauce, simmer the sugar and water 1 minute, cool 5 minutes, whisk in the matcha.'), 'cooling time'),
    ('cold liquid into caramel', lambda c: c['recipes'][3]['method'].__setitem__(4, 'For the sauce, cook the sugar to amber; slowly whisk in the espresso and cream; cool 15 minutes.'), 'heating cue'),
    ('vanilla pod vs bean', lambda c: c['recipes'][0]['method'].__setitem__(1, 'Heat the cream, milk, sugar, vanilla pod and scraped seeds to 80–85 °C (176–185 °F). Do not boil.'), 'two names'),
    ('sieved in tip, not in list', lambda c: (c['recipes'][9]['base'][3].__setitem__(0, 'Blueberry purée'),
                                              c['recipes'][9]['notes'].__setitem__(1, 'Sieve the purée well so the cream stays smooth.')), 'sieved'),
    # round 5 (7 Dec 2026)
    ('too little fruit for the purée', lambda c: c['recipes'][7]['notes'].__setitem__(0, 'Blend 180 g (1½ cups) raspberries, fresh or frozen; sieve for the purée.'), 'sieved purée'),
    ('US amount in a tip differs from the tool', lambda c: c['recipes'][7]['notes'].__setitem__(0, 'Blend 220 g (2 cups) raspberries, fresh or frozen; sieve for the purée.'), 'US amount in text'),
    ('same word starts two garnish lines', lambda c: c['recipes'][9]['sauce'][3].__setitem__(0, 'Blueberries, mint'), 'starts two lines'),
    ('sieved purée with no fruit amount', lambda c: c['recipes'][7]['notes'].__setitem__(0, 'Frozen raspberries work well for both the purée and the coulis.'), 'how much fruit'),
    ('tagline repeats a word', lambda c: c['recipes'][4].__setitem__('tagline', 'Tropical coconut with toasted coconut and lime.'), 'repeats the word'),
    # rules that had no test before the catalogue (7 Dec 2026)
    ('no garnish at all', lambda c: (c['recipes'][1]['sauce'].pop(), c['recipes'][1]['notes'].__setitem__(1, 'Use a good bar of chocolate.')), 'no garnish'),
    ('bloom water not 5x gelatin', lambda c: c['recipes'][0]['base'][5].__setitem__(1, '20 g'), 'bloom water'),
    ('sugar too high', lambda c: c['recipes'][0]['base'][2].__setitem__(1, '140 g'), 'sugar'),
    ('US measure changed by hand', lambda c: c['recipes'][0]['base'][0].__setitem__(2, '2 cups'), 'tool gives'),
    ('base item never used', lambda c: c['recipes'][2]['base'].insert(3, ['Almond extract', '2 g', '½ tsp']), 'not mentioned'),
    ('method never says 6', lambda c: c['recipes'][0]['method'].__setitem__(3, 'Pour into lightly oiled 120 ml (½ cup) moulds. Chill for 6 hours or overnight.'), 'never says 6'),
    ('step too long', lambda c: c['recipes'][0]['method'].__setitem__(0, 'Bloom the gelatin in the cold water for 10 minutes, stirring once or twice so that no dry lumps of powder are left.'), 'chars'),
    ('no ratio rules for the dish', lambda c: c.__setitem__('dish', 'Tiramisu'), 'no ratio rules'),
    ('same tip on two cards', lambda c: c['recipes'][1]['notes'].__setitem__(0, c['recipes'][0]['notes'][0]), 'same tip on cards'),
    ('sieve for the purée, not in list', lambda c: c['recipes'][7]['base'][3].__setitem__(0, 'Raspberry purée'), 'sieved'),
])
def test_checker_warns(fault, change, expect, tmp_path):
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
])
def test_us_measures(name, uk, us):
    assert us_measures.us_measure(name, uk)[0] == us


def test_every_us_conversion_close():
    for r in GOOD['recipes']:
        for item in r['base'] + r['sauce']:
            us, err = us_measures.us_measure(item[0], item[1])
            assert err <= 0.08, f'{item[0]} {item[1]} -> {us} off by {err:.0%}'


def test_unknown_ingredient_has_no_silent_conversion():
    with pytest.raises(KeyError):
        us_measures.us_measure('Saffron threads', '1 g')


def test_precheck_fails_an_unaccepted_warning():
    sys.path.insert(0, str(ROOT / 'tools'))
    from precheck import unaccepted
    warns = ['content: card 02: gelatin 0.91% of base', 'content: card 05: tagline repeats the word', 'render: note']
    acc = [{'match': 'card 02: gelatin 0.91%', 'why': 'chocolate firms the set'}]
    assert unaccepted(warns, acc) == ['content: card 05: tagline repeats the word']
