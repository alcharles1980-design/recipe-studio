"""Automated pre-post check for one post (run before the independent review; both must pass before posting).

  python tools/precheck.py content/pannacotta.json

1. Content rules: tools/validate.py (ratios, formats, °C/°F, UK + US measures, lists vs method, enzyme fruits).
2. Assets: every photo the content names exists; the cover photo exists.
3. Render: re-renders all slides; FAIL on any text that still overflows; slide count = recipes + 2; 1080 x 1440 each.
4. Writes slides/<dish>/precheck.json (verdict, findings, content hash) for the independent reviewer.
Exit code 1 on FAIL.
"""
import hashlib
import io
import json
import sys
from contextlib import redirect_stdout
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'tools'))


def unaccepted(warns, accepted):
    """Content warnings not covered by an entry of the content file's "accepted_warnings" (each entry: a text that
    appears in the warning, plus why it is fine). Catalogue E93: a warning nobody read must not pass."""
    keys = [a['match'] if isinstance(a, dict) else a for a in accepted]
    return [w for w in warns if w.startswith(('content:', 'caption:', 'render:')) and not any(k in w for k in keys)]


def main(content_path):
    content_path = Path(content_path)
    c = json.loads(content_path.read_text())
    fails, warns = [], []

    import validate
    validate.out = {'FAIL': [], 'WARN': [], 'OK': []}
    validate.check(content_path)
    fails += [f'content: {x}' for x in validate.out['FAIL']]
    warns += [f'content: {x}' for x in validate.out['WARN']]
    for w in unaccepted(warns, c.get('accepted_warnings', [])):
        fails.append(f'unaccepted warning (fix it, or add it to "accepted_warnings" with the reason): {w}')

    photo_dir = ROOT / c['photos']
    for f in [c['cover']['photo']] + [r['photo'] for r in c['recipes']]:
        if not (photo_dir / f).exists():
            fails.append(f'assets: missing {f}')

    import render
    buf = io.StringIO()
    with redirect_stdout(buf):
        files = render.render(content_path)
    log = buf.getvalue()
    for line in log.splitlines()[1:]:
        (fails if 'STILL OVERFLOWS' in line else warns).append(f'render: {line.strip()}')
    want = len(c['recipes']) + 2
    # E154: shrunk text is a warning nobody reads at a glance - it fails unless accepted (as content warnings do, E93)
    for w in unaccepted([x for x in warns if x.startswith('render:')], c.get('accepted_warnings', [])):
        fails.append(f'unaccepted warning (shorten the text, or add it to "accepted_warnings" with the reason): {w}')
    if len(files) != want:
        fails.append(f'render: {len(files)} slides, expected {want}')
    for f in files:
        if Image.open(f).size != (1080, 1440):
            fails.append(f'render: {f.name} is not 1080 x 1440')

    # the caption pack (Section 8), when it exists: content/<dish>_caption.json (catalogue E100-E107)
    cap_path = content_path.with_name(content_path.stem + '_caption.json')
    cap_sha = None
    if cap_path.exists():
        import caption
        cap, cc = caption.load(cap_path)
        cfails, cwarns = caption.check(cap, cc)
        fails += [f'caption: {x}' for x in cfails]
        cw = [f'caption: {x}' for x in cwarns]
        warns += cw
        for w in unaccepted(cw, c.get('accepted_warnings', [])):
            fails.append(f'unaccepted warning (fix it, or add it to "accepted_warnings" with the reason): {w}')
        if not cfails:
            with redirect_stdout(io.StringIO()):
                caption.main(['export', str(cap_path)])
        cap_sha = hashlib.sha256(cap_path.read_bytes()).hexdigest()

    verdict = 'FAIL' if fails else 'PASS'
    out = {'verdict': verdict, 'content': str(content_path), 'content_sha256': hashlib.sha256(content_path.read_bytes()).hexdigest(),
           'caption': str(cap_path) if cap_sha else None, 'caption_sha256': cap_sha,
           'checked_at': datetime.now(timezone.utc).isoformat(timespec='seconds'), 'slides': [f.name for f in files],
           'fails': fails, 'warnings': warns}
    dest = files[0].parent / 'precheck.json'
    dest.write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print(f'PRECHECK {verdict}: {len(fails)} fail, {len(warns)} warning -> {dest.relative_to(ROOT)}')
    for x in fails:
        print('  FAIL', x)
    for x in warns:
        print('  warn', x)
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
