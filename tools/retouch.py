"""Retouch small defects (specks, crumbs) with OpenCV inpainting, and record exactly what was done.

  python tools/retouch.py IN OUT --spot X,Y[,R] [--spot ...] [--ellipse X,Y,AX,AY] [--auto] [--radius N]
         [--log assets/<dish>/RETOUCH.json --as NAME]

  --spot X,Y[,R]        a dark speck at X,Y (pixels in IN); R = mask radius (default 4). The darkest pixel within
                        10 px of X,Y is used, so approximate positions from a crop are fine.
  --ellipse X,Y,AX,AY   an elliptical mask (crumbs, larger marks), exact position.
  --auto                add every speck tools/photo_check.py finds on the dessert's sides.
  --despeckle X0,Y0,X1,Y1[,T]  every small dark dot inside the box (T grey levels darker than its surroundings,
                        default 10) on a smooth area: for a mousse full of flecks the model added (catalogue E132).
  --radius N            inpaint radius (default 4).
  --log FILE --as NAME  append {name, source, out, spots, ellipses, radius} to a JSON log, so the photo can be re-made
                        (catalogue E70: every published photo can be reproduced).

The log for panna cotta is assets/pannacotta/RETOUCH.json. Check the result at 3-4x before using it.
"""
import argparse
import json
import sys
from datetime import date
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from photo_check import specks  # noqa: E402


def despeckle_mask(img, box, thresh=10, max_area=40, flat=6.0):
    """Mask of small dark dots inside box=(x0, y0, x1, y1): darker than the local median by thresh, at most max_area
    pixels each, on a smooth area (the median's own gradient under flat), so glass edges and garnish stay."""
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    med = cv2.medianBlur(g, 15).astype(np.float32)
    d = med - g.astype(np.float32)
    grad = cv2.morphologyEx(med, cv2.MORPH_GRADIENT, np.ones((9, 9), np.uint8))
    x0, y0, x1, y1 = box
    cand = np.zeros(g.shape, np.uint8)
    sub = (d[y0:y1, x0:x1] > thresh) & (grad[y0:y1, x0:x1] < flat * 3)
    cand[y0:y1, x0:x1] = sub.astype(np.uint8) * 255
    n, lab, stats, _ = cv2.connectedComponentsWithStats(cand, 8)
    mask = np.zeros(g.shape, np.uint8)
    for k in range(1, n):
        if stats[k, cv2.CC_STAT_AREA] <= max_area:
            mask[lab == k] = 255
    return cv2.dilate(mask, np.ones((3, 3), np.uint8)), int((n - 1))


def retouch(img, spots=(), ellipses=(), radius=4, search=10, extra_mask=None):
    """Returns (new image, spots actually used [(x, y, r)], ellipses used)."""
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    d = cv2.medianBlur(g, 15).astype(np.float32) - g.astype(np.float32)
    mask = np.zeros(g.shape, np.uint8) if extra_mask is None else extra_mask.copy()
    used = []
    for x, y, r in spots:
        win = d[max(0, y - search):y + search + 1, max(0, x - search):x + search + 1]
        j, i = np.unravel_index(np.argmax(win), win.shape)
        cx, cy = max(0, x - search) + int(i), max(0, y - search) + int(j)
        cv2.circle(mask, (cx, cy), r, 255, -1)
        used.append((cx, cy, r))
    for x, y, ax, ay in ellipses:
        cv2.ellipse(mask, (x, y), (ax, ay), 0, 0, 360, 255, -1)
    return cv2.inpaint(img, mask, radius, cv2.INPAINT_TELEA), used, list(ellipses)


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('src'), ap.add_argument('out')
    ap.add_argument('--spot', action='append', default=[])
    ap.add_argument('--ellipse', action='append', default=[])
    ap.add_argument('--auto', action='store_true')
    ap.add_argument('--despeckle', action='append', default=[])
    ap.add_argument('--radius', type=int, default=4)
    ap.add_argument('--log'), ap.add_argument('--as', dest='name')
    a = ap.parse_args(argv)
    img = cv2.imread(a.src)
    spots = []
    for s in a.spot:
        v = [int(t) for t in s.split(',')]
        spots.append((v[0], v[1], v[2] if len(v) > 2 else 4))
    if a.auto:
        spots += [(x, y, 4) for x, y, _, _ in specks(img)]
    ellipses = [tuple(int(t) for t in e.split(',')) for e in a.ellipse]
    extra, boxes = None, []
    for b in a.despeckle:
        v = [int(t) for t in b.split(',')]
        m, _ = despeckle_mask(img, tuple(v[:4]), v[4] if len(v) > 4 else 10)
        extra = m if extra is None else cv2.bitwise_or(extra, m)
        boxes.append({'box': v[:4], 'thresh': v[4] if len(v) > 4 else 10, 'pixels': int((m > 0).sum())})
    out, used, ell = retouch(img, spots, ellipses, a.radius, extra_mask=extra)
    params = [cv2.IMWRITE_JPEG_QUALITY, 92] if a.out.lower().endswith(('.jpg', '.jpeg')) else []
    cv2.imwrite(a.out, out, params)
    print(f'{a.out}: {len(used)} spot(s), {len(ell)} ellipse(s), {len(boxes)} despeckle box(es) inpainted')
    if a.log:
        log = Path(a.log)
        entries = json.loads(log.read_text()) if log.exists() else []
        entries.append({'name': a.name or Path(a.out).name, 'date': date.today().isoformat(), 'source': a.src,
                        'out': a.out, 'spots': used, 'ellipses': ell, 'despeckle': boxes, 'radius': a.radius})
        log.write_text(json.dumps(entries, indent=1))
        print(f'logged in {log}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
