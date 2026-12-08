"""The error catalogue: train the skill on its own mistakes.

skill/errors.yaml is the source of truth (every error found so far, how to prevent it, how it is caught).

  python tools/errors.py checklist [STAGE ...]   # the pre-flight list: what to do from the start, by stage
  python tools/errors.py review                  # what only a person can check (for the independent reviewer)
  python tools/errors.py metrics                 # findings per review round, per dish (are we getting better?)
  python tools/errors.py ingest reviews/<file>.md # after a review: add each tagged finding to its error's `seen`
                                                 # (rows "| n | SEVERITY | E-id or NEW | ..."); prints the NEW ones
  python tools/errors.py md                      # regenerate skill/references/0_errors.md from the yaml
  python tools/errors.py check                   # coverage: exit 1 if anything is out of step (see below)

`check` fails when:
  - an entry is missing a field, has an unknown stage or check, or reuses an id;
  - an `auto` / `auto+review` / `tool` entry names a rule that is not in tools/*.py or a test that is not in tests/*.py;
    a `precheck` entry names a rule that is not in tools/precheck.py;
  - a finding in reviews/*.md is not in any entry's `seen` list (every finding must teach the skill something);
  - an entry's `seen` points at a finding that does not exist;
  - skill/references/0_errors.md is not what `md` would write.
tests/test_errors_catalogue.py runs `check`, so pytest fails too.
"""
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
YAML = ROOT / 'skill' / 'errors.yaml'
MD = ROOT / 'skill' / 'references' / '0_errors.md'
STAGES = ['concept', 'ingredients', 'quantities', 'method', 'tips', 'imagery', 'prompts', 'layout', 'copy', 'caption',
          'review', 'process']
STAGE_NAMES = {'concept': 'Concept and flavour plan (Section 1)', 'ingredients': 'Ingredients (Section 2)',
               'quantities': 'Quantities and US measures (Section 3)', 'method': 'Method and food safety (Section 4)',
               'tips': 'Quick Tips (Section 4)', 'imagery': 'Photos: checking them (Section 5)',
               'prompts': 'Photos: writing the prompts (Section 5)', 'layout': 'Layout and render (Section 6)',
               'copy': 'Titles and taglines (Section 6)', 'caption': 'Caption, hashtags, alt text (Section 8)',
               'review': 'Review loop (Section 7)', 'process': 'Working rules for the agent (all sections)'}
CHECKS = {'auto', 'auto+review', 'precheck', 'tool', 'review', 'process', 'pending'}
NEEDS_TEST = {'auto', 'auto+review', 'tool'}
FIELDS = ('id', 'stage', 'title', 'what', 'prevent', 'check', 'seen', 'ref')
ROW = re.compile(r'^\|\s*(\d+)\s*\|\s*(BLOCKER|MAJOR|MINOR)\s*\|')


def load():
    return yaml.safe_load(YAML.read_text())


def reviews():
    """{(dish, round): {'file', 'verdict', 'counts', 'rows': {n: severity}}} from reviews/<dish>_<date>[_rN].md."""
    out = {}
    for f in sorted((ROOT / 'reviews').glob('*.md')):
        m = re.match(r'(.+?)_(\d{4}-\d{2}-\d{2})(?:_r(\d+))?$', f.stem)
        if not m:
            continue
        text = f.read_text()
        key = (m.group(1), int(m.group(3) or 1))
        v = re.search(r'Verdict:\s*(PASS|FAIL)', text)
        c = re.search(r'(\d+) BLOCKER, (\d+) MAJOR, (\d+) MINOR', text)
        rows = {}
        for line in text.splitlines():
            r = ROW.match(line)
            if r and int(r.group(1)) not in rows:   # first table only: the findings (follow-up tables come later)
                rows[int(r.group(1))] = r.group(2)
            elif rows and line.startswith('## '):
                break
        counted = tuple(sum(1 for x in rows.values() if x == k) for k in ('BLOCKER', 'MAJOR', 'MINOR'))
        out[key] = {'file': f.name, 'date': m.group(2), 'verdict': v.group(1) if v else '?',
                    'counts': counted, 'stated': tuple(int(x) for x in c.groups()) if c else None, 'rows': rows}
    return out


def parse_seen(s):
    m = re.match(r'(\S+) r(\d+)#(\d+)$', s)
    return (m.group(1), int(m.group(2)), int(m.group(3))) if m else None


def severity_index(revs):
    return {(d, r, n): sev for (d, r), v in revs.items() for n, sev in v['rows'].items()}


def worst(entry, sev):
    order = {'BLOCKER': 0, 'MAJOR': 1, 'MINOR': 2}
    found = [sev.get(parse_seen(s)) for s in entry.get('seen', []) if parse_seen(s)]
    found = [x for x in found if x]
    if found:
        return min(found, key=order.get)
    return 'build' if entry.get('seen') else '-'


def times(entry):
    return sum(1 for s in entry.get('seen', []) if parse_seen(s))


def tag(entry):
    return {'auto': 'auto', 'auto+review': 'auto + look', 'precheck': 'precheck', 'tool': 'tool', 'review': 'look',
            'process': 'rule', 'pending': 'to build'}[entry['check']]


def checklist(entries, stages=None):
    lines = []
    for st in stages or STAGES:
        es = [e for e in entries if e['stage'] == st and not e.get('retired')]
        if not es:
            continue
        lines.append(f'### {STAGE_NAMES[st]}')
        for e in es:
            lines.append(f"- [ ] **{e['id']} {e['title']}** ({tag(e)}). {' '.join(e['prevent'].split())}")
        lines.append('')
    return '\n'.join(lines)


def metrics_table(revs):
    lines = ['| Dish | Round | Date | Verdict | BLOCKER | MAJOR | MINOR | Total |', '|---|---|---|---|---|---|---|---|']
    for (d, r), v in sorted(revs.items()):
        b, M, m = v['counts']
        lines.append(f"| {d} | {r} | {v['date']} | {v['verdict']} | {b} | {M} | {m} | {b + M + m} |")
    return '\n'.join(lines)


def first_pass_note(revs):
    notes = []
    for d in sorted({k[0] for k in revs}):
        rounds = sorted(r for (dd, r) in revs if dd == d)
        first = next((r for r in rounds if revs[(d, r)]['verdict'] == 'PASS'), None)
        notes.append(f"{d}: {len(rounds)} rounds" + (f", first PASS in round {first}" if first else ', no PASS yet'))
    return 'So far - ' + '; '.join(notes) + '.'


def render_md(entries, revs):
    sev = severity_index(revs)
    live = [e for e in entries if not e.get('retired')]
    by_check = Counter(e['check'] for e in live)
    caught = by_check['auto'] + by_check['auto+review'] + by_check['precheck'] + by_check['tool']
    top = sorted(live, key=lambda e: (-times(e), e['id']))[:8]
    out = [
        '# 0. Known errors: check these from the start',
        '',
        '<!-- GENERATED by `python tools/errors.py md` from skill/errors.yaml. Do not edit by hand: edit the yaml. -->',
        '',
        'Every mistake this skill has made, what to do from the start so it never happens again, and how it is caught.',
        'It is how the skill learns: every review finding becomes a rule here, and where possible an automatic check.',
        '',
        '## How to use it',
        '1. **Before a new post:** read the whole pre-flight checklist below once. Each line is a rule that a past',
        '   review had to teach us.',
        '2. **At each section of SKILL.md:** `python tools/errors.py checklist <stage>` prints that stage\'s list.',
        '   Tick it before moving on.',
        '3. **Reviewer:** `python tools/errors.py review` prints what only a person can check; the report tags every',
        '   finding with its error id, or NEW.',
        '4. **After every review round** (the update protocol, below), add what was learned and re-run `md` and `check`.',
        '',
        '## Update protocol (after every review round, before the next fix)',
        '1. For each finding, find its error in `skill/errors.yaml` and add `"<dish> r<round>#<n>"` to its `seen` list.',
        '2. No match? Add a new entry (next free id in its stage band): what went wrong, the **prevent** rule, the stage.',
        '3. Can a script catch it? Add a rule to `tools/validate.py` (or a tool) **and** a test that breaks the good post',
        '   in exactly that way; set `check: auto` with the rule text and test name. Otherwise `check: review`.',
        '4. Put the prevent rule into the skill reference named in `ref` too, so the author meets it while writing.',
        '5. `python tools/errors.py md && python tools/errors.py check && python -m pytest -q tests/`; commit with',
        '   the fixes.',
        '6. Found a faster or better way (not a mistake)? Add it to `docs/LEARNINGS.md`.',
        '',
        '## Are we getting better? (from reviews/)',
        '',
        metrics_table(revs),
        '',
        'Goal: the first review of a new dish passes with no BLOCKER or MAJOR. ' + first_pass_note(revs),
        '',
        f"## Coverage: {len(live)} errors; {caught} caught by a script or tool "
        f"({by_check['auto']} auto, {by_check['auto+review']} auto + look, {by_check['precheck']} precheck, "
        f"{by_check['tool']} tool); {by_check['review']} only by looking; {by_check['process']} working rules; "
        f"{by_check['pending']} for the caption stage still to build.",
        '',
        '**Most frequent so far:** ' + '; '.join(f"{e['id']} {e['title']} ({times(e)})" for e in top if times(e)) + '.',
        '',
        '## Pre-flight checklist (what to do from the start)',
        '(auto = validate.py / precheck catches it; look = only a person sees it; tool = run the named tool; '
        'rule = how to work)',
        '',
        checklist(entries),
        '## The catalogue',
        '',
        '| Id | Stage | Error | What goes wrong | Seen | Worst | Caught by | Rule in |',
        '|---|---|---|---|---|---|---|---|',
    ]
    for e in entries:
        how = tag(e) + (f": `{e['rule']}`" if e.get('rule') else '') + (f" / test `{e['test']}`" if e.get('test') else '')
        seen = ', '.join(s.replace(' ', ' ') for s in e.get('seen', []))
        title = e['title'] + (f" (retired: {e['retired']})" if e.get('retired') else '')
        out.append(f"| {e['id']} | {e['stage']} | {title} | {' '.join(e['what'].split())} | {seen} | "
                   f"{worst(e, sev)} | {how} | {e['ref']} |")
    out.append('')
    return '\n'.join(out)


def test_cases():
    """{error id: [(fault, expected text)]} from the CATCHES and WARNS lists of every tests/test_*.py."""
    import importlib.util
    out = defaultdict(list)
    for f in sorted((ROOT / 'tests').glob('test_*.py')):
        if 'CATCHES =' not in f.read_text():
            continue
        spec = importlib.util.spec_from_file_location(f'_cases_{f.stem}', f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for eid, fault, _, expect in list(mod.CATCHES) + list(getattr(mod, 'WARNS', [])):
            out[eid].append((fault, expect))
    return out


def test_files_with(name):
    """Test files that contain `name` (a test function or case name)."""
    return [p for p in (ROOT / 'tests').glob('*.py') if name in p.read_text()]


def check(entries, revs):
    problems = []
    ids = [e.get('id') for e in entries]
    for i, n in Counter(ids).items():
        if n > 1:
            problems.append(f'id {i} used {n} times')
    code = '\n'.join(p.read_text() for p in (ROOT / 'tools').glob('*.py'))
    pre = (ROOT / 'tools' / 'precheck.py').read_text()
    tests = '\n'.join(p.read_text() for p in (ROOT / 'tests').glob('*.py'))
    sev = severity_index(revs)
    cases = test_cases()
    by_id = {e.get('id'): e for e in entries}
    for eid, cs in cases.items():
        if eid not in by_id:
            problems.append(f'tests tag unknown error id {eid}: {[c[0] for c in cs]}')
        elif by_id[eid]['check'] not in NEEDS_TEST:
            problems.append(f"{eid} is proven by tests {[c[0] for c in cs]} - set its check to auto or auto+review")
    covered = defaultdict(list)
    for e in entries:
        miss = [f for f in FIELDS if not e.get(f)]
        if miss:
            problems.append(f"{e.get('id')}: missing {miss}")
            continue
        if e['stage'] not in STAGES:
            problems.append(f"{e['id']}: unknown stage {e['stage']}")
        if e['check'] not in CHECKS:
            problems.append(f"{e['id']}: unknown check {e['check']}")
        if e['check'] in NEEDS_TEST | {'precheck'}:
            if not e.get('rule'):
                problems.append(f"{e['id']}: check {e['check']} needs a rule")
            elif e['rule'] not in (pre if e['check'] == 'precheck' else code):
                problems.append(f"{e['id']}: rule text not found in tools: {e['rule']!r}")
        if e['check'] in NEEDS_TEST:
            # proven = a case in tests/test_checks.py tagged with this id, or a named test in a file that cites the id
            tagged = cases.get(e['id'], [])
            # (each tagged case passing in pytest proves the check prints its expected text)
            named = e.get('test')
            named_ok = bool(named) and any(e['id'] in p.read_text() for p in test_files_with(named))
            if named and not named_ok:
                problems.append(f"{e['id']}: test {named!r} not found in a tests/ file that cites {e['id']}")
            if not tagged and not named_ok:
                problems.append(f"{e['id']}: check {e['check']} but no test proves it - add a case tagged "
                                f"'{e['id']}' to CATCHES / WARNS in tests/test_checks.py (or a named test citing the id)")
        for s in e['seen']:
            if s == 'build':
                continue
            p = parse_seen(s)
            if not p:
                problems.append(f"{e['id']}: bad seen entry {s!r} (use '<dish> r<round>#<n>' or 'build')")
            elif p not in sev:
                problems.append(f"{e['id']}: seen {s!r} is not a finding in reviews/")
            else:
                covered[p].append(e['id'])
    for (d, r), v in sorted(revs.items()):
        if v['stated'] and v['stated'] != v['counts']:
            problems.append(f"{v['file']}: counts line says {v['stated']}, the findings table has {v['counts']}")
    for k in sorted(sev):
        if k not in covered:
            problems.append(f'finding {k[0]} r{k[1]}#{k[2]} ({sev[k]}) is in no error entry - classify it')
    want = render_md(entries, revs)
    if not MD.exists() or MD.read_text() != want:
        problems.append(f'{MD.relative_to(ROOT)} is out of date - run: python tools/errors.py md')
    return problems


def ingest(path):
    """Add "<dish> r<round>#<n>" to the seen list of each finding's tagged error. Returns (added, new_rows)."""
    f = Path(path)
    m = re.match(r'(.+?)_(\d{4}-\d{2}-\d{2})(?:_r(\d+))?$', f.stem)
    dish, rnd = m.group(1), int(m.group(3) or 1)
    text = YAML.read_text()
    added, new_rows, rows_seen = [], [], set()
    for line in f.read_text().splitlines():
        if rows_seen and line.startswith('## '):   # E156: the findings table only - follow-up tables come later
            break
        r = re.match(r'^\|\s*(\d+)\s*\|\s*(BLOCKER|MAJOR|MINOR)\s*\|\s*([^|]*?)\s*\|', line)
        if not r or int(r.group(1)) in rows_seen:
            continue
        rows_seen.add(int(r.group(1)))
        n, ids = int(r.group(1)), re.findall(r'E\d+', r.group(3))
        if not ids:
            new_rows.append(line[:160])
            continue
        for eid in ids:
            ref = f'{dish} r{rnd}#{n}'
            block = re.search(rf'(?ms)^- id: {eid}\n.*?^  seen: \[(.*?)\]', text)
            if not block:
                new_rows.append(f'unknown id {eid}: ' + line[:140])
                continue
            items = [s.strip() for s in block.group(1).replace('\n', ' ').split(',') if s.strip()]
            if ref in items:
                continue
            items.append(ref)
            body, lines, cur = ', '.join(items), [], '  seen: ['
            for it in items:                      # wrap at 118 characters, continuation indented 4
                piece = it + ', '
                if len(cur) + len(piece) > 118:
                    lines.append(cur.rstrip())
                    cur = '    '
                cur += piece
            new_seen = '\n'.join(lines + [cur.rstrip().rstrip(',') + ']'])
            text = text[:block.start(1) - len('  seen: [')] + new_seen + text[block.end(1) + 1:]
            added.append((eid, ref))
    YAML.write_text(text)
    load()                                        # fail loudly if the edit broke the yaml
    return added, new_rows


def main(argv):
    cmd = argv[0] if argv else 'checklist'
    entries, revs = load(), reviews()
    if cmd == 'checklist':
        bad = [s for s in argv[1:] if s not in STAGES]
        if bad:
            print(f'unknown stage {bad}; stages: {" ".join(STAGES)}')
            return 2
        print(checklist(entries, argv[1:] or None))
    elif cmd == 'review':
        es = [e for e in entries if e['check'] in ('review', 'auto+review') and not e.get('retired')]
        print('What only a person can check (tag each finding with its id, or NEW):\n')
        for e in es:
            print(f"- {e['id']} {e['title']}: {' '.join(e['what'].split())}")
    elif cmd == 'metrics':
        print(metrics_table(revs))
    elif cmd == 'ingest':
        added, new_rows = ingest(argv[1])
        for eid, ref in added:
            print(f'{eid} += {ref}')
        for row in new_rows:
            print('NEW - classify by hand (new entry or an existing id):', row)
        print(f'{len(added)} added, {len(new_rows)} to classify. Then: python tools/errors.py md && python tools/errors.py check')
    elif cmd == 'md':
        MD.write_text(render_md(entries, revs))
        print(f'wrote {MD.relative_to(ROOT)}')
    elif cmd == 'check':
        problems = check(entries, revs)
        for p in problems:
            print('PROBLEM', p)
        n = sum(len(v['rows']) for v in revs.values())
        print(f"{len(entries)} errors, {n} review findings classified" if not problems else f'{len(problems)} problem(s)')
        return 1 if problems else 0
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
