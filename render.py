"""Render a recipe carousel to Instagram-ready slides (1080 x 1440 PNG, 3:4, the profile grid's own shape).

  python render.py content/pannacotta.json [OUTDIR]

Reads the post's content file (cover, recipes, closing) and its photos, writes 01_cover.png, 02..11 recipe cards and
12_closing.png, plus a contact sheet, and prints any layout warnings (text that had to shrink or still overflows).
Brand settings are in BRAND below. Fonts (Playfair Display, EB Garamond; SIL Open Font Licence) are in fonts/.
"""
import html
import json
import re
import sys
import tempfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
W, H = 1080, 1440

BRAND = {
    'name': 'Easy Recipes Made Simple',
    'handle': '@easy_recipes_simple',
    'ink': '#2B2420',
    'muted': '#6E6155',
    'gold': '#A9875B',
    'spelling': 'UK',
}


def esc(s):
    # keep numbers with their units on one line: 80–85 °C, (176–185 °F), 400 g
    s = html.escape(str(s)).replace('\u00a0', ' ')
    s = re.sub(r'(\d) (?=[A-Za-z°½])', '\\1\u00a0', s)               # 6 hours, 9 g, 80 °C stay together
    return re.sub(r'\(?\d+–\d+\u00a0?°[CF]\)?', lambda m: f'<span style="white-space:nowrap">{m.group(0)}</span>', s)


def background_colour(photos):
    """Mean colour of the photos' top strip (the shadow-free backdrop), so the slide background matches the photos."""
    px = []
    for p in photos:
        im = Image.open(p).convert('RGB')
        w, h = im.size
        px.append(im.crop((0, 0, w, int(h * 0.06))).resize((1, 1), Image.LANCZOS).getpixel((0, 0)))
    r, g, b = (round(sum(c[i] for c in px) / len(px)) for i in range(3))
    return f'#{r:02X}{g:02X}{b:02X}'


def thumbs(recipes, photo_dir, tmp):
    """Square crops around the dessert for the closing slide."""
    out = {}
    for r in recipes:
        im = Image.open(photo_dir / r['photo']).convert('RGB')
        w, h = im.size
        s = int(h * 0.80)
        cx, cy = w // 2, int(h * 0.50)
        crop = im.crop((cx - s // 2, cy - s // 2, cx + s // 2, cy + s // 2)).resize((360, 360), Image.LANCZOS)
        p = tmp / f"thumb_{r['n']}.jpg"
        crop.save(p, quality=92)
        out[r['n']] = p
    return out


def css(bg):
    f = (ROOT / 'fonts').as_uri()
    faces = ''.join(
        f"@font-face{{font-family:'{fam}';src:url('{f}/{file}-latin-{wt}-{st}.woff2');font-weight:{wt};font-style:{st}}}"
        for fam, file in [('Playfair', 'playfair-display'), ('Garamond', 'eb-garamond')]
        for wt in (400, 500, 600) for st in ('normal', 'italic'))
    b = BRAND
    return faces + f"""
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;background:{bg};overflow:hidden}}
body{{position:relative;color:{b['ink']};font-family:'Garamond',serif;-webkit-font-smoothing:antialiased;
  font-variant-numeric:lining-nums;font-feature-settings:'lnum' 1}}
.abs{{position:absolute;left:0;width:{W}px;text-align:center}}
.kicker{{font-family:'Playfair';font-weight:500;font-size:19px;letter-spacing:.34em;text-transform:uppercase;
  display:flex;align-items:center;justify-content:center;gap:28px}}
.kicker:before,.kicker:after{{content:'';width:64px;height:1px;background:{b['ink']};opacity:.55}}
.num{{font-family:'Playfair';font-style:italic;font-weight:400}}
.title{{font-family:'Playfair';font-weight:500;line-height:1.06}}
.tag{{font-family:'Garamond';font-style:italic;color:{b['muted']};letter-spacing:.02em}}
.photo{{position:absolute;left:0;width:{W}px;background-size:cover;background-repeat:no-repeat;
  -webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 70px,#000 calc(100% - 60px),transparent 100%),
                     linear-gradient(to right,transparent 0,#000 60px,#000 calc(100% - 60px),transparent 100%);
  -webkit-mask-composite:source-in;mask-composite:intersect}}
.h{{font-family:'Playfair';font-weight:600;font-size:20px;letter-spacing:.3em;text-transform:uppercase}}
.serves{{font-family:'Garamond';font-style:italic;font-size:20px;color:{b['muted']};letter-spacing:.02em}}
.sub{{font-family:'Playfair';font-weight:500;font-size:14px;letter-spacing:.26em;text-transform:uppercase;color:{b['gold']};
  margin:12px 0 2px}}
.row{{display:flex;justify-content:space-between;align-items:baseline;font-size:20.5px;line-height:27px;
  border-bottom:1px solid rgba(60,45,30,.13);padding:0 2px}}
.row span:last-child{{white-space:nowrap;padding-left:14px}}
.step{{display:flex;gap:14px;font-size:20.5px;line-height:26px;margin-top:11px}}
.step i{{flex:0 0 26px;height:26px;border:1px solid {b['gold']};border-radius:50%;font-style:normal;font-size:15px;
  line-height:24px;text-align:center;font-family:'Playfair';color:{b['ink']};margin-top:1px}}
.notes{{position:absolute;left:56px;width:968px;border-radius:18px;background:rgba(120,92,58,.075);display:flex;align-items:center}}
.notes .lab{{flex:0 0 218px;text-align:center;font-family:'Playfair';font-weight:600;font-size:18px;letter-spacing:.28em;
  text-transform:uppercase;line-height:30px}}
.notes .bar{{width:1px;align-self:stretch;margin:20px 0;background:rgba(60,45,30,.25)}}
.notes ul{{list-style:none;padding:16px 70px 16px 26px;font-size:19.5px;line-height:29px}}
.notes li:before{{content:'•';color:{b['gold']};margin-right:12px}}
.foot{{font-family:'Playfair';font-size:15px;letter-spacing:.3em;text-transform:uppercase;color:{b['muted']}}}
"""


def page(bg, body):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{css(bg)}</style></head><body>{body}</body></html>'


def card(c, r, photo):
    t1, t2 = r['title']
    base = ''.join(f'<div class="row"><span>{esc(a)}</span><span>{esc(b)}</span></div>' for a, b in r['base'])
    sauce = ''.join(f'<div class="row"><span>{esc(a)}</span><span>{esc(b)}</span></div>' for a, b in r['sauce'])
    steps = ''.join(f'<div class="step"><i>{i}</i><span>{esc(s)}</span></div>' for i, s in enumerate(r['method'], 1))
    notes = ''.join(f'<li>{esc(n)}</li>' for n in r['notes'])
    return f"""
<div class="abs kicker fit1" style="top:46px">{esc(c['series'])}</div>
<div class="abs num" style="top:78px;font-size:84px;line-height:100px">{esc(r['n'])}</div>
<div class="abs title fit1" style="top:180px;font-size:58px">{esc(t1)}</div>
<div class="abs title fit1" style="top:242px;font-size:58px">{esc(t2)}</div>
<div class="abs tag fit1" style="top:316px;font-size:27px;padding:0 90px">{esc(r['tagline'])}</div>
<div class="photo" style="top:358px;height:486px;background-image:url('{photo}');background-position:center 52%"></div>
<div class="box" style="position:absolute;left:62px;top:858px;width:436px;height:356px">
  <div style="display:flex;justify-content:space-between;align-items:baseline"><span class="h">Ingredients</span>
  <span class="serves">{esc(c['serves'])}</span></div>
  <div style="margin-top:6px">{base}</div>
  <div class="sub">Sauce &amp; garnish</div>{sauce}
</div>
<div style="position:absolute;left:528px;top:866px;width:1px;height:340px;background:rgba(60,45,30,.22)"></div>
<div class="box" style="position:absolute;left:556px;top:858px;width:464px;height:356px">
  <div class="h">Method</div>{steps}
</div>
<div class="notes box" style="top:1228px;height:136px"><div class="lab">Chef’s<br>Notes</div><div class="bar"></div><ul>{notes}</ul></div>
<div class="abs foot" style="top:1392px">{esc(BRAND['handle'])}</div>"""


def cover(c, photo):
    cv = c['cover']
    sub = '<br>'.join(esc(s) for s in cv['subtitle'])
    return f"""
<div class="photo" style="top:560px;height:880px;background-image:url('{photo}');background-position:center 60%;
  -webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 160px,#000 100%);-webkit-mask-composite:source-over"></div>
<div class="abs kicker" style="top:72px">{esc(BRAND['name'])}</div>
<div class="abs num" style="top:112px;font-size:150px;line-height:160px">{esc(cv['number'])}</div>
<div class="abs title fit1" style="top:282px;font-size:94px;letter-spacing:.05em;text-transform:uppercase">{esc(cv['title'])}</div>
<div class="abs num fit1" style="top:392px;font-size:76px;line-height:90px">{esc(cv['script'])}</div>
<div class="abs" style="top:500px;display:flex;justify-content:center"><div style="width:90px;height:1px;background:{BRAND['ink']};opacity:.55"></div></div>
<div class="abs tag" style="top:522px;font-size:30px;line-height:40px">{sub}</div>
<div class="abs foot" style="top:1392px">{esc(BRAND['handle'])}</div>"""


def closing(c, th):
    cl = c['closing']
    tiles = ''.join(
        f"""<div style="width:178px;text-align:center"><div style="width:178px;height:178px;border-radius:16px;
        background:url('{th[r['n']].as_uri()}') center/cover"></div>
        <div style="font-family:'Playfair';font-style:italic;font-size:22px;margin-top:10px">{esc(r['n'])}</div>
        <div class="fit1" style="font-size:19px;line-height:23px;white-space:nowrap">{esc(r['short'])}</div></div>"""
        for r in c['recipes'])
    bookmark = (f'<svg width="34" height="44" viewBox="0 0 34 44"><path d="M3 2h28v39L17 31 3 41z" fill="none" '
                f'stroke="{BRAND["ink"]}" stroke-width="2.4" stroke-linejoin="round"/></svg>')
    return f"""
<div class="abs kicker fit1" style="top:66px">{esc(c['series'])}</div>
<div class="abs num fit1" style="top:118px;font-size:58px;line-height:72px">{esc(cl['heading'])}</div>
<div style="position:absolute;left:58px;top:250px;width:964px;display:flex;flex-wrap:wrap;gap:34px 18px">{tiles}</div>
<div class="abs" style="top:860px;display:flex;justify-content:center"><div style="width:90px;height:1px;background:{BRAND['ink']};opacity:.55"></div></div>
<div class="abs" style="top:930px;display:flex;justify-content:center;align-items:center;gap:22px">{bookmark}
  <span style="font-family:'Playfair';font-size:44px">{esc(cl['save'])}</span></div>
<div class="abs tag" style="top:1040px;font-size:30px">Share it with someone who loves dessert.</div>
<div class="abs" style="top:1150px;font-family:'Playfair';font-style:italic;font-size:46px">Follow {esc(BRAND['handle'])}</div>
<div class="abs tag" style="top:1222px;font-size:30px">{esc(cl['follow'])}</div>
<div class="abs foot" style="top:1392px">{esc(BRAND['name'])}</div>"""


FIT_JS = """
() => {
  const warn = [];
  // one-line elements: shrink until they fit the slide width minus margins
  document.querySelectorAll('.fit1').forEach(el => {
    el.style.whiteSpace = 'nowrap';
    let fs = parseFloat(getComputedStyle(el).fontSize), n = 0;
    const max = el.parentElement.classList.contains('abs') || el.classList.contains('abs') ? 1080 - 120 : el.parentElement.clientWidth;
    const width = () => { const r = document.createRange(); r.selectNodeContents(el); return r.getBoundingClientRect().width; };
    while (width() > max && n < 40) { fs *= 0.97; el.style.fontSize = fs + 'px'; n++; }
    if (n) warn.push('shrunk one-line text: ' + el.textContent.trim().slice(0, 40) + ' x' + n);
  });
  // boxes: shrink text inside until nothing overflows the box
  document.querySelectorAll('.box').forEach(el => {
    let n = 0;
    while (el.scrollHeight > el.clientHeight + 1 && n < 25) {
      el.querySelectorAll('.row,.step,li,.notes ul').forEach(x => {
        const s = getComputedStyle(x); x.style.fontSize = parseFloat(s.fontSize) * 0.97 + 'px';
        if (s.lineHeight !== 'normal') x.style.lineHeight = parseFloat(s.lineHeight) * 0.97 + 'px';
      });
      n++;
    }
    if (n) warn.push('shrunk box text x' + n + ': ' + el.textContent.trim().slice(0, 30));
    if (el.scrollHeight > el.clientHeight + 1) warn.push('STILL OVERFLOWS: ' + el.textContent.trim().slice(0, 30));
  });
  return warn;
}"""


def render(content_path, outdir=None):
    from playwright.sync_api import sync_playwright
    c = json.loads(Path(content_path).read_text())
    photo_dir = ROOT / c['photos']
    outdir = Path(outdir or ROOT / 'slides' / Path(content_path).stem)
    outdir.mkdir(parents=True, exist_ok=True)
    bg = background_colour([photo_dir / r['photo'] for r in c['recipes']])
    tmp = Path(tempfile.mkdtemp())
    th = thumbs(c['recipes'], photo_dir, tmp)
    pages = [('01_cover', cover(c, (photo_dir / c['cover']['photo']).as_uri()))]
    for i, r in enumerate(c['recipes'], 2):
        pages.append((f'{i:02d}_{Path(r["photo"]).stem[3:]}', card(c, r, (photo_dir / r['photo']).as_uri())))
    pages.append((f'{len(pages) + 1:02d}_closing', closing(c, th)))
    files, warnings = [], {}
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = br.new_page(viewport={'width': W, 'height': H}, device_scale_factor=1)
        for name, body in pages:
            f = tmp / f'{name}.html'
            f.write_text(page(bg, body))
            pg.goto(f.as_uri())
            pg.evaluate('document.fonts.ready')
            w = pg.evaluate(FIT_JS)
            if w:
                warnings[name] = w
            out = outdir / f'{name}.png'
            pg.screenshot(path=str(out), full_page=False)
            files.append(out)
        br.close()
    sheet = Image.new('RGB', (4 * 270, 3 * 360), 'white')
    for i, f in enumerate(files):
        sheet.paste(Image.open(f).convert('RGB').resize((270, 360), Image.LANCZOS), ((i % 4) * 270, (i // 4) * 360))
    sheet.save(outdir / 'contact_sheet.jpg', quality=90)
    print('background', bg, '| slides', len(files), '->', outdir)
    for k, v in warnings.items():
        print(' ', k, '|', '; '.join(v))
    return files


if __name__ == '__main__':
    render(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
