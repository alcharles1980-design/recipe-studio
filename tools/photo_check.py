"""Speck scanner (error catalogue E62: specks carried from the base image into every flavour).

Specks were found in 4 of the 5 panna cotta reviews. They start in the base image that every flavour is edited from,
so the hard gate is on that base; on finished photos the scan is an aid (dusted or vanilla toppings make it noisy).

  python tools/photo_check.py base IMG          # before any edit run: must report 0 specks (exit 1 otherwise)
  python tools/photo_check.py edits results/<tag>/edits   # E131: flags frames with a corrupted (blocky) background
  python tools/photo_check.py post content/<dish>.json
        # every card photo: candidate specks on the dessert's sides, plus a crop sheet to look at
        # slides/<dish>/speck_candidates.jpg (cards whose base has vanilla are skipped: specks are expected there)

Retouch with OpenCV inpaint (see skill/references/5_imagery.md 5.5) and run again.
"""
import json
import re
import sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
# the dessert's sides in the house framing (1792 x 896 card photos, 1440 x 1152 cover): fractions of height / width
BAND = (0.42, 0.66, 0.36, 0.64)
# the cover's dish (1440 x 1152): wider and higher in the frame; scanned too since omelette r1#4 (E62)
COVER_BAND = (0.22, 0.72, 0.12, 0.88)


def specks(img, band=BAND, thr=22):
    """Small, isolated dark dots inside the band. Returns [(x, y, area, contrast)]."""
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    h, w = g.shape
    bg = cv2.medianBlur(g, 15).astype(np.float32)
    d = bg - g.astype(np.float32)
    roi = np.zeros(g.shape, bool)
    roi[int(band[0] * h):int(band[1] * h), int(band[2] * w):int(band[3] * w)] = True
    n, _, st, cen = cv2.connectedComponentsWithStats(((d > thr) & roi).astype(np.uint8))
    loose = d > 8
    pts = np.array(cen[1:]) if n > 1 else np.zeros((0, 2))
    out = []
    for i in range(1, n):
        a = int(st[i][4])
        if not 1 <= a <= 30:
            continue
        x, y = int(cen[i][0]), int(cen[i][1])
        near = np.hypot(pts[:, 0] - x, pts[:, 1] - y) < 25
        if near.sum() > 1 or (near & (st[1:, 4] > 30)).any():
            continue                     # a dusting, seeds or a garnish edge: dots in company are not lone specks
        if loose[max(0, y - 9):y + 10, max(0, x - 9):x + 10].sum() > 3 * a + 25:
            continue                     # sits in a textured patch
        out.append((x, y, a, int(d[y, x])))
    return out


def crop_sheet(items, out, size=96, zoom=3):
    """items: [(label, img, (x, y))]; writes a grid of zoomed crops so a person can judge each candidate."""
    if not items:
        return None
    cols = 6
    rows = (len(items) + cols - 1) // cols
    tile = size * zoom
    sheet = np.full((rows * (tile + 22), cols * tile, 3), 255, np.uint8)
    for k, (label, img, (x, y)) in enumerate(items):
        h, w = img.shape[:2]
        x0, y0 = min(max(0, x - size // 2), w - size), min(max(0, y - size // 2), h - size)
        c = cv2.resize(img[y0:y0 + size, x0:x0 + size], (tile, tile), interpolation=cv2.INTER_NEAREST)
        cv2.circle(c, ((x - x0) * zoom, (y - y0) * zoom), 14, (0, 0, 255), 1)
        r, q = divmod(k, cols)
        sheet[r * (tile + 22) + 22:r * (tile + 22) + 22 + tile, q * tile:(q + 1) * tile] = c
        cv2.putText(sheet, label, (q * tile + 4, r * (tile + 22) + 16), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 0, 0), 1)
    cv2.imwrite(str(out), sheet, [cv2.IMWRITE_JPEG_QUALITY, 90])
    return out


BG_NOISE_MAX = 10.0   # E131: a good frame's background varies by about 2-3 grey levels; a corrupted one by about 34


def background_noise(img):
    """Mean per-channel standard deviation of the top-left background patch (the seamless cream backdrop)."""
    h, w = img.shape[:2]
    patch = img[int(h * .02):int(h * .33), int(w * .01):int(w * .22)].astype(float)
    return float(patch.std(axis=(0, 1)).mean())


def skips_scan(recipe):
    """Vanilla bean, seeds or paste leave real specks, so the scan skips those cards; vanilla extract does not (E138)."""
    return any(re.search(r'vanilla (bean|seed|paste|pod)', x[0].lower()) for x in recipe['base'])


def main(argv):
    if len(argv) < 2 or argv[0] not in ('base', 'post', 'edits'):
        print(__doc__)
        return 2
    if argv[0] == 'edits':
        bad = 0
        for f in sorted(Path(argv[1]).glob('*.png')):
            if f.stem.endswith('_specks'):
                continue
            n = background_noise(cv2.imread(str(f)))
            flag = n > BG_NOISE_MAX
            bad += flag
            print(f"{f.name:32s} background noise {n:5.1f}" + ('   CORRUPTED - do not use' if flag else ''))
        print(f'{bad} corrupted frame(s)' if bad else 'EDITS PASS: no corrupted frames')
        return 1 if bad else 0
    if argv[0] == 'base':
        img = cv2.imread(argv[1])
        found = specks(img)
        out = Path(argv[1]).with_name(Path(argv[1]).stem + '_specks.jpg')
        crop_sheet([(f'{x},{y}', img, (x, y)) for x, y, _, _ in found], out)
        print(f"{argv[1]}: {len(found)} speck(s) {found}" + (f" -> {out}" if found else ''))
        print('BASE FAIL: retouch before any edit run' if found else 'BASE PASS')
        return 1 if found else 0
    c = json.loads(Path(argv[1]).read_text())
    photos = ROOT / c['photos']
    items, report = [], {}
    for r in c['recipes']:
        if skips_scan(r):
            report[r['n']] = 'skipped (vanilla: specks expected)'
            continue
        img = cv2.imread(str(photos / r['photo']))
        found = specks(img)
        report[r['n']] = len(found)
        items += [(f"{r['n']} {x},{y}", img, (x, y)) for x, y, _, _ in found[:12]]
    cov = c.get('cover', {}).get('photo')
    if cov and (photos / cov).exists():
        img = cv2.imread(str(photos / cov))
        found = specks(img, band=COVER_BAND)
        report['cover'] = len(found)
        items += [(f'cover {x},{y}', img, (x, y)) for x, y, _, _ in found[:12]]
    out = ROOT / 'slides' / c['dish'].lower().replace(' ', '') / 'speck_candidates.jpg'
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet = crop_sheet(items, out)
    for k, v in report.items():
        print(f'card {k}: {v}')
    print(f'candidates: {len(items)}' + (f' -> look at {sheet} (dusting and seeds are fine; lone dots are not)' if sheet else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
