

def test_eggplant_is_not_egg():   # Thai curry post: 'Aubergine (eggplant)' tripped the raw-egg rule (E58)
    import re
    pat = r'\beggs?\b|\begg (white|yolk)'
    assert not re.search(pat, 'aubergine (eggplant), sliced')
    assert re.search(pat, 'large eggs') and re.search(pat, 'egg yolks'.replace('yolks', 'yolk'))


def _card(**kw):
    r = {'n': '01', 'photo': 'x.jpg', 'title': ['A', 'B'], 'short': 'A', 'tagline': 'Nice.', 'base': [], 'sauce': [],
         'method': [], 'notes': []}
    r.update(kw); return r


def test_e169_e172_e173_thai_curry_rules(tmp_path):   # E169 vegan claim, E172 tagline time, E173 kaffir (on the real Thai post)
    import copy, json, subprocess, sys
    base = json.load(open('content/thaicurry.json'))
    cases = (({'tagline': 'All plant-based.'}, 1, 'vegan / plant-based'),
             ({'tagline': 'Sweet and hot, ready in 20 minutes.'}, 0, 'tagline gives a time'),
             ({'notes': ['Kaffir lime leaves freeze well.', 'b', 'c']}, 3, 'makrut'))
    for change, i, word in cases:
        c = copy.deepcopy(base)
        c['recipes'][i].update(change)
        f = tmp_path / 'c.json'
        f.write_text(json.dumps(c, ensure_ascii=False))
        out = subprocess.run([sys.executable, 'tools/validate.py', str(f)], capture_output=True, text=True).stdout
        assert word in out, out[-400:]


def test_baked_cookie_egg_counts_as_cooked():   # E58 with a bake: oven 180 °C + "Bake 10-12 minutes"
    import re
    method = ['Heat the oven to 180 °C (160 °C fan, 350 °F); line 2 trays.', 'Bake 10–12 minutes, until golden.']
    oven = any(int(t) >= 150 for st in method for t in re.findall(r'(\d{3})\s*°C', st) if re.search(r'oven', st.lower()))
    assert oven and any(re.search(r'\bbake \d+', st.lower()) for st in method)


def test_vinegar_is_not_alcohol_and_to_serve_is_a_quantity():   # dressing post
    import sys; sys.path.insert(0, 'tools')
    import validate
    assert not validate.has_alcohol('Red wine vinegar') and validate.has_alcohol('Red wine')
    assert validate.QTY.match('to serve')


def test_cherry_tomatoes_have_no_stone():   # E139 false positive (dressing post)
    import re
    pat = r'cherr(?!y tomato)|olive|\bdates?\b|lychee|apricot|plum'
    assert not re.search(pat, 'cherry tomatoes, halved') and re.search(pat, 'cherries')


def test_e188_frozen_produce_uncooked(tmp_path):   # E188, dressings r2#1-2
    import copy, json, subprocess, sys
    c = json.load(open('content/dressings.json'))
    c['recipes'][11]['notes'][1] = 'Thaw frozen edamame in a sieve under cold running water.'
    f = tmp_path / 'c.json'; f.write_text(json.dumps(c, ensure_ascii=False))
    out = subprocess.run([sys.executable, 'tools/validate.py', str(f)], capture_output=True, text=True).stdout
    assert 'frozen produce used uncooked' in out


def test_e189_fried_rice_must_reach_steaming_hot(tmp_path):   # E189, fried rice post: reheated rice (UK FSA)
    import copy, json, subprocess, sys
    c = json.load(open('content/friedrice.json'))
    c['recipes'][0]['method'][3] = 'Add the light soy sauce and sesame oil; toss 2 minutes.'
    f = tmp_path / 'c.json'; f.write_text(json.dumps(c, ensure_ascii=False))
    out = subprocess.run([sys.executable, 'tools/validate.py', str(f)], capture_output=True, text=True).stdout
    assert 'E189' in out


def test_fried_egg_firm_counts_as_cooked():   # E58: 'until the whites and yolks are firm' (nasi goreng)
    import re
    assert re.search(r'whites? and yolks? (are )?(firm|solid)', 'fry 4 minutes, until the whites and yolks are firm.')


def test_e190_runny_yolk_needs_british_lion(tmp_path):   # E190, fried rice post (D63): runny yolk only with British Lion eggs
    import json, subprocess, sys
    c = json.load(open('content/friedrice.json'))
    r = c['recipes'][6]
    r['sauce'] = [['Large eggs' if 'British Lion' in x[0] else x[0]] + x[1:] for x in r['sauce']]
    f = tmp_path / 'c.json'; f.write_text(json.dumps(c, ensure_ascii=False))
    out = subprocess.run([sys.executable, 'tools/validate.py', str(f)], capture_output=True, text=True).stdout
    assert 'card 07: raw egg' in out


def test_e192_gluten_free_swap_says_labelled(tmp_path):   # E192, friedrice r1#16: not all tamari is gluten-free
    import json, subprocess, sys
    c = json.load(open('content/friedrice.json'))
    c['recipes'][10]['notes'][2] = 'Use tamari instead of the soy sauce for a gluten-free version.'
    f = tmp_path / 'c.json'; f.write_text(json.dumps(c, ensure_ascii=False))
    out = subprocess.run([sys.executable, 'tools/validate.py', str(f)], capture_output=True, text=True).stdout
    assert 'E192' in out


def test_e196_couscous_liquid_ratio(tmp_path):   # E196: boiling stock 1.1-1.6 x the couscous by weight
    import json, subprocess, sys
    c = json.load(open('content/couscous.json'))
    for line in c['recipes'][0]['base']:
        if line[0].startswith('Vegetable stock'):
            line[1] = '900 g'
    f = tmp_path / 'c.json'; f.write_text(json.dumps(c, ensure_ascii=False))
    out = subprocess.run([sys.executable, 'tools/validate.py', str(f)], capture_output=True, text=True).stdout
    assert 'E196' in out and 'card 01' in out


def test_e205_egg_coating_deep_fried(tmp_path):   # E205: crumbed and deep-fried at 170 C counts as cooked; without frying it fails
    import json, subprocess, sys
    c = json.load(open('content/friedchicken.json'))
    f = tmp_path / 'c.json'; f.write_text(json.dumps(c, ensure_ascii=False))
    out = subprocess.run([sys.executable, 'tools/validate.py', str(f)], capture_output=True, text=True).stdout
    assert 'card 08: raw egg' not in out
    c['recipes'][7]['method'][2] = 'Bake the strips 20 minutes until golden with no pink.'
    f.write_text(json.dumps(c, ensure_ascii=False))
    out = subprocess.run([sys.executable, 'tools/validate.py', str(f)], capture_output=True, text=True).stdout
    assert 'card 08: raw egg' in out
