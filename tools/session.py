"""Pick up and hand off a recipe-studio session (any chat, agent or person).

  python tools/session.py start          # new chat: what is done, what is in flight, what to do next (read-only)
  python tools/session.py status DISH    # where one post stands, stage by stage, and its next action
  python tools/session.py end            # before stopping: every hand-off check; exit 1 if any fails

`start` and `status` change nothing. `end` runs the tests and the generated-file checks but writes nothing either;
it tells you what to fix. The stage of a post is read from the files each stage leaves behind, so it is true even
after a restart or a lost chat.
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def sh(*cmd):
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def section(text, title):
    """The body of a '## title...' section of a markdown file."""
    m = re.search(rf'^## {re.escape(title)}.*?$\n(.*?)(?=^## |\Z)', text, re.S | re.M)
    return m.group(1).strip() if m else ''


def reviews(dish):
    """[(round, verdict, file)] in round order. Round-1 files have no _rN suffix."""
    out = []
    for f in sorted((ROOT / 'reviews').glob(f'{dish}_*.md')):
        m = re.search(r'_r(\d+)\.md$', f.name)
        v = re.search(r'^Verdict:\s*\**\s*(PASS|FAIL)', f.read_text(), re.M | re.I)
        out.append((int(m.group(1)) if m else 1, v.group(1).upper() if v else '?', f.name))
    return sorted(out)


def stage(dish):
    """[(stage, done, detail)] and the next action, from the files on disk."""
    rows, nxt = [], None
    brief = ROOT / 'dishes' / f'{dish}.md'
    rows.append(('1 brief', brief.exists(), f'dishes/{dish}.md'))
    specs = sorted((ROOT / 'jobs').glob(f'spec_{dish}*.py'))
    rows.append(('5 photo spec', bool(specs), ', '.join(s.name for s in specs) or 'none'))
    assets = ROOT / 'assets' / dish
    jpgs = sorted(p.name for p in assets.glob('*.jpg')) if assets.exists() else []
    cover = 'cover.jpg' in jpgs
    rows.append(('5 photos picked', bool(jpgs) and cover, f'{len(jpgs)} jpg, cover {"yes" if cover else "NO"}; '
                                                         f'SOURCES.md {"yes" if (assets / "SOURCES.md").exists() else "NO"}'))
    content = ROOT / 'content' / f'{dish}.json'
    if content.exists():
        code, out = sh(sys.executable, 'tools/validate.py', str(content))
        last = out.splitlines()[-1] if out else '?'
        rows.append(('6 cards', '0 FAIL' in last, f'content/{dish}.json: {last}'))
    else:
        rows.append(('6 cards', False, 'no content file'))
    cap = ROOT / 'content' / f'{dish}_caption.json'
    rows.append(('8 caption', cap.exists(), f'content/{dish}_caption.json' if cap.exists() else 'none'))
    pre = ROOT / 'slides' / dish / 'precheck.json'
    if pre.exists() and content.exists():
        p = json.loads(pre.read_text())
        fresh = p.get('content_sha256') == sha(content) and (not cap.exists() or p.get('caption_sha256') == sha(cap))
        rows.append(('7 precheck', p.get('verdict') == 'PASS' and fresh,
                     f"{p.get('verdict')}, {'matches' if fresh else 'STALE (files changed since)'} the content"))
    else:
        rows.append(('7 precheck', False, 'not run'))
    rv = reviews(dish)
    last_rv = rv[-1] if rv else None
    passed = bool(last_rv) and last_rv[1] == 'PASS' and rows[-1][1]
    rows.append(('7 review', passed, (f'round {last_rv[0]} {last_rv[1]} ({last_rv[2]})' if last_rv else 'none')
                 + ('' if not last_rv or rows[-1][1] else '; content changed after it: needs a confirmation round')))
    hand = (ROOT / 'HANDOVER.md').read_text()
    delivered = bool(re.search(rf'posts/{re.escape(dish)}/', hand)) and 'DONE' in next(
        (l for l in hand.splitlines() if f'posts/{dish}/' in l), '')
    rows.append(('9 delivered', delivered, 'HANDOVER status row says DONE' if delivered else 'not recorded'))

    done = {name: ok for name, ok, _ in rows}
    if done['9 delivered']:
        later = [n for n, ok, _ in rows[:-1] if not ok]
        nxt = ('Delivered. Ask Albert for the post link; after 48 hours read saves, sends and reach.'
               + (f' (Checks added since now flag: {", ".join(later)}; change the post only if Albert asks, then a'
                  ' confirmation round.)' if later else ''))
    elif not done['1 brief']:
        nxt = 'Section 1: settle the dish with Albert (one AskUserQuestion), then write the brief and its validate RULES.'
    elif not done['5 photo spec']:
        nxt = 'Section 5: write jobs/spec_<dish>.py from the house style and run the photo job (check jobs/JOBS.tsv first).'
    elif not done['5 photos picked']:
        nxt = 'Section 5: fetch the job, make contact sheets, pick at 2x, then ask Albert to approve photos and pick the cover.'
    elif not done['6 cards']:
        nxt = 'Section 6: build content (jobs/build_<dish>_content.py), us_measures fill, validate to 0 FAIL / 0 WARN.'
    elif not done['8 caption']:
        nxt = 'Section 8: write content/<dish>_caption.json, caption.py check.'
    elif not done['7 precheck']:
        nxt = 'Section 7: render.py, pytest, precheck.py until PASS (re-run after every change).'
    elif not done['7 review']:
        r = (last_rv[0] + 1) if last_rv else 1
        nxt = (f'Section 7: independent review round {r} ' + ('(confirmation prompt)' if last_rv and last_rv[1] == 'PASS'
               else '(full prompt)' + (f'; first ingest and fix {last_rv[2]}' if last_rv else '')) + '.')
    else:
        nxt = 'Section 9: upload to Hugging Face, package the skill, send slides + caption, update HANDOVER.'
    return rows, nxt


def dishes():
    return sorted({p.stem for p in (ROOT / 'content').glob('*.json') if not p.stem.endswith('_caption')}
                  | {p.stem for p in (ROOT / 'dishes').glob('*.md')})


def unfetched_jobs():
    log = ROOT / 'jobs' / 'JOBS.tsv'
    if not log.exists():
        return []
    rows = [l.split('\t') for l in log.read_text().splitlines()[1:] if l.strip()]
    return [r for r in rows if not (ROOT / 'results' / r[1]).exists()]


def start():
    print('# Pick-up report (read-only)\n')
    code, out = sh('git', 'status', '--short')
    _, head = sh('git', 'log', '--oneline', '-3')
    _, ahead = sh('git', 'status', '-sb')
    print('Git:', 'clean' if not out else f'{len(out.splitlines())} uncommitted change(s)', '|', ahead.splitlines()[0])
    print(head, '\n')
    hand = (ROOT / 'HANDOVER.md').read_text()
    now = section(hand, '0. Now')
    print('## HANDOVER "Now" block\n' + (now or 'MISSING - write it (see skill Section S).') + '\n')
    inflight = [d for d in dishes() if stage(d)[0][-1][1] is False]
    print('## Posts not yet delivered')
    for d in inflight:
        print(f'- {d}: next -> {stage(d)[1]}')
    if not inflight:
        print('- none')
    jobs = unfetched_jobs()
    print('\n## GPU jobs launched but not fetched (check: python jobs/launch.py status JOB)')
    print('\n'.join(f'- {r[1]} job {r[2]} ({r[3]}, {r[4]} s, {r[0]} UTC)' for r in jobs) or '- none')
    q = section(hand, '2a. Open questions')
    openq = [l for l in q.splitlines() if re.match(r'\d+\. ', l) and 'ANSWERED' not in l.upper() and '~~' not in l]
    print(f'\n## Open questions for Albert: {len(openq)} (HANDOVER 2a)')
    print('\n## Next: run `python -m pytest -q tests/` once, then follow the Now block. One post per chat.')


def status(dish):
    rows, nxt = stage(dish)
    print(f'# {dish}')
    for name, ok, detail in rows:
        print(f"{'[x]' if ok else '[ ]'} {name:16} {detail}")
    print(f'\nNext: {nxt}')


def end():
    checks = []
    code, out = sh(sys.executable, '-m', 'pytest', '-q', 'tests/')
    checks.append(('tests pass', code == 0, out.splitlines()[-1] if out else ''))
    code, out = sh(sys.executable, 'tools/errors.py', 'check')
    checks.append(('error catalogue consistent', code == 0, out.splitlines()[-1] if out else ''))
    code, out = sh(sys.executable, 'tools/prompts_doc.py', '--check')
    checks.append(('docs/PROMPTS.md current', code == 0, out.splitlines()[-1] if out else ''))
    for d in dishes():
        rows, nxt = stage(d)
        pre = dict((n, ok) for n, ok, _ in rows)
        if (ROOT / 'slides' / d / 'precheck.json').exists() and not pre['7 precheck']:
            checks.append((f'{d}: precheck fresh', False, 'content changed since precheck: re-run precheck.py'))
    hand = (ROOT / 'HANDOVER.md').read_text()
    checks.append(('HANDOVER has a Now block', bool(section(hand, '0. Now')), 'see skill Section S'))
    jobs = unfetched_jobs()
    checks.append(('no unfetched GPU job', not jobs, ', '.join(r[1] for r in jobs) or ''))
    code, out = sh('git', 'status', '--short')
    checks.append(('everything committed', not out, f'{len(out.splitlines())} change(s)' if out else ''))
    _, sb = sh('git', 'status', '-sb')
    checks.append(('pushed', 'ahead' not in sb.splitlines()[0], sb.splitlines()[0]))
    _, changed = sh('git', 'log', '-1', '--format=%H', '--', 'skill/easy-recipes-post.skill')
    _, skill_changed = sh('git', 'log', '-1', '--format=%H', '--', 'skill/SKILL.md', 'skill/references', 'skill/errors.yaml')
    if changed and skill_changed:
        code, _ = sh('git', 'merge-base', '--is-ancestor', skill_changed, changed)
        checks.append(('skill package rebuilt after the last skill change', code == 0,
                       'python tools/package_skill.py, then send it to Albert'))
    bad = 0
    for name, ok, detail in checks:
        bad += not ok
        print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f'  ({detail})' if detail else ''))
    print('\nHAND-OFF READY' if not bad else f'\n{bad} check(s) to fix before you stop')
    return 1 if bad else 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['start']:
        start()
    elif a[:1] == ['status'] and len(a) == 2:
        status(a[1])
    elif a[:1] == ['end']:
        sys.exit(end())
    else:
        print(__doc__)
        sys.exit(2)
