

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
