"""Render a recipe carousel to Instagram-ready slides (1080 x 1440 PNG, 3:4, the profile grid's own shape).

  python render.py content/pannacotta.json [--theme A] [--only 1,2] [--out DIR]

Reads the post's content file (cover, recipes, closing) and its photos, writes 01_cover.png, 02..11 recipe cards and
12_closing.png, plus a contact sheet, and prints any layout warnings (text that had to shrink or still overflows).
Brand settings are in BRAND; font pairings in THEMES (all SIL Open Font Licence, files in fonts/).
"""
import argparse
import html
import json
import re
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
    'theme': 'A',
    'spelling': 'UK',
}

# CSS family name -> (file prefix in fonts/, weights, styles)
FONTFILES = {
    'Playfair': ('playfair-display', (400, 500, 600), ('normal', 'italic')),
    'EB Garamond': ('eb-garamond', (400, 500, 600), ('normal', 'italic')),
    'Bodoni Moda': ('bodoni-moda', (400, 500, 600, 700), ('normal', 'italic')),
    'Jost': ('jost', (400, 500, 600, 700), ('normal', 'italic')),
    'Cormorant': ('cormorant-garamond', (400, 500, 600, 700), ('normal', 'italic')),
    'Pinyon': ('pinyon-script', (400,), ('normal',)),
    'Lora': ('lora', (400, 500, 600, 700), ('normal', 'italic')),
    'DM Serif': ('dm-serif-display', (400,), ('normal', 'italic')),
    'Manrope': ('manrope', (400, 500, 600, 700), ('normal',)),
}

# Each role: (family, weight, style, size scale). Template sizes are set for theme A and scaled per role.
THEMES = {
    'A': {'name': 'Classic', 'about': 'Playfair Display + EB Garamond',
          'display': ('Playfair', 500, 'normal', 1.0), 'num': ('Playfair', 400, 'italic', 1.0),
          'script': ('Playfair', 400, 'italic', 1.0), 'italic': ('EB Garamond', 400, 'italic', 1.0),
          'body': ('EB Garamond', 400, 'normal', 1.0), 'label': ('Playfair', 500, 'normal', 1.0)},
    'B': {'name': 'Editorial', 'about': 'Bodoni Moda + Jost',
          'display': ('Bodoni Moda', 500, 'normal', 1.0), 'num': ('Bodoni Moda', 400, 'italic', 1.0),
          'script': ('Bodoni Moda', 400, 'italic', 1.0), 'italic': ('Bodoni Moda', 400, 'italic', 0.86),
          'body': ('Jost', 400, 'normal', 0.88), 'label': ('Jost', 500, 'normal', 0.95)},
    'C': {'name': 'Romantic', 'about': 'Cormorant Garamond + Pinyon Script + Lora',
          'display': ('Cormorant', 600, 'normal', 1.1), 'num': ('Cormorant', 500, 'italic', 1.12),
          'script': ('Pinyon', 400, 'normal', 1.3), 'italic': ('Cormorant', 500, 'italic', 1.1),
          'body': ('Lora', 400, 'normal', 0.88), 'label': ('Cormorant', 700, 'normal', 1.08)},
    'D': {'name': 'Modern', 'about': 'DM Serif Display + Manrope',
          'display': ('DM Serif', 400, 'normal', 1.0), 'num': ('DM Serif', 400, 'italic', 1.0),
          'script': ('DM Serif', 400, 'italic', 1.0), 'italic': ('DM Serif', 400, 'italic', 0.9),
          'body': ('Manrope', 400, 'normal', 0.84), 'label': ('Manrope', 600, 'normal', 0.88)},
}
T = THEMES[BRAND['theme']]


def px(n, role):
    return f'{n * T[role][3]:.1f}px'


def font(role):
    fam, wt, st, _ = T[role]
    return f"font-family:'{fam}';font-weight:{wt};font-style:{st}"


def esc(s):
    """Escape, and keep numbers with their units on one line: 80–85 °C, (176–185 °F), 400 g, 6 hours."""
    s = html.escape(str(s)).replace('\u00a0', ' ')
    s = re.sub(r'(\d) (?=[A-Za-z°½])', '\\1\u00a0', s)
    s = re.sub(r'([¼½¾⅓⅔⅛]) (?=[A-Za-z])', '\\1\u00a0', s)   # (¾ cup) never splits (mousse r1#4)
    s = re.sub(r'\b\d+–\d+\u00a0[a-z]+', lambda m: f'<span style="white-space:nowrap">{m.group(0)}</span>', s)  # 4–5 minutes
    return re.sub(r'\(?\d+–\d+\u00a0?°[CF]\)?', lambda m: f'<span style="white-space:nowrap">{m.group(0)}</span>', s)


def background_colour(photos):
    """Mean colour of the photos' top strip (the shadow-free backdrop), so the slide background matches the photos."""
    px_ = []
    for p in photos:
        im = Image.open(p).convert('RGB')
        w, h = im.size
        px_.append(im.crop((0, 0, w, int(h * 0.06))).resize((1, 1), Image.LANCZOS).getpixel((0, 0)))
    r, g, b = (round(sum(c[i] for c in px_) / len(px_)) for i in range(3))
    return f'#{r:02X}{g:02X}{b:02X}'


def thumbs(recipes, photo_dir, tmp):
    """Square crops around the dessert for the closing slide."""
    out = {}
    for r in recipes:
        im = Image.open(photo_dir / r['photo']).convert('RGB')
        w, h = im.size
        s = int(h * 0.86)
        cx, cy = w // 2, int(h * max(0.43, min(0.5, r.get('thumb_y', 0.47))))   # thumb_y: a tall garnish (r1#18)
        crop = im.crop((cx - s // 2, cy - s // 2, cx + s // 2, cy + s // 2)).resize((360, 360), Image.LANCZOS)
        p = tmp / f"thumb_{r['n']}.jpg"
        crop.save(p, quality=92)
        out[r['n']] = p
    return out


ICONS = {  # 36 x 36 line icons, drawn in the brand gold
    'hat': ('<path d="M11 24v5.5h14V24"/><path d="M11 24h14"/><path d="M15 24v-4M18 24v-5M21 24v-4"/>'
            '<path d="M11 24c-3.3-.6-5.5-3.2-5.5-6.3 0-3.5 2.9-6.3 6.4-6.3.4 0 .8 0 1.2.1C14.2 8.6 16 7 18 7s3.8 1.6 '
            '4.9 4.5c.4-.1.8-.1 1.2-.1 3.5 0 6.4 2.8 6.4 6.3 0 3.1-2.2 5.7-5.5 6.3"/>'),
    'clock': '<circle cx="18" cy="18" r="13"/><path d="M18 10v8.5l5.5 3.2"/>',
    'cards': ('<rect x="12" y="4.5" width="18" height="23" rx="2.5"/><rect x="6" y="9" width="18" height="23" rx="2.5" '
              'fill="BG"/><path d="M10 16h10M10 20.5h10M10 25h6"/>'),
}


def icon(name, bg):
    return (f'<svg width="38" height="38" viewBox="0 0 36 36" fill="none" stroke="{BRAND["gold"]}" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICONS[name].replace("BG", bg)}</svg>')


def css(bg):
    root = (ROOT / 'fonts').as_uri()
    faces = ''.join(
        f"@font-face{{font-family:'{fam}';src:url('{root}/{pre}-latin-{wt}-{st}.woff2');font-weight:{wt};font-style:{st}}}"
        for fam, (pre, wts, sts) in FONTFILES.items() for wt in wts for st in sts)
    b = BRAND
    return faces + f"""
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;background:{bg};overflow:hidden}}
body{{position:relative;color:{b['ink']};{font('body')};-webkit-font-smoothing:antialiased;
  font-variant-numeric:lining-nums;font-feature-settings:'lnum' 1}}
.abs{{position:absolute;left:0;width:{W}px;text-align:center}}
.kicker{{{font('label')};font-size:{px(19, 'label')};letter-spacing:.34em;text-transform:uppercase;
  display:flex;align-items:center;justify-content:center;gap:28px}}
.kicker:before,.kicker:after{{content:'';width:64px;height:1px;background:{b['ink']};opacity:.55}}
.num{{{font('num')}}}
.script{{{font('script')}}}
.title{{{font('display')};line-height:1.06}}
.tag{{{font('italic')};color:{b['muted']};letter-spacing:.02em}}
.photo{{position:absolute;left:0;width:{W}px;background-size:cover;background-repeat:no-repeat;
  -webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 70px,#000 calc(100% - 60px),transparent 100%),
                     linear-gradient(to right,transparent 0,#000 60px,#000 calc(100% - 60px),transparent 100%);
  -webkit-mask-composite:source-in;mask-composite:intersect}}
.h{{{font('label')};font-weight:600;font-size:{px(20, 'label')};letter-spacing:.3em;text-transform:uppercase}}
.serves{{{font('italic')};font-size:{px(20, 'italic')};color:{b['muted']};letter-spacing:.02em}}
.sub{{{font('label')};font-size:{px(14, 'label')};letter-spacing:.26em;text-transform:uppercase;color:{b['gold']};
  margin:9px 0 1px}}
.row{{display:grid;grid-template-columns:1fr 60px 124px;column-gap:10px;align-items:baseline;
  font-size:{px(20.5, 'body')};line-height:{px(25.5, 'body')};border-bottom:1px solid rgba(60,45,30,.13);padding:0 2px}}
.row .uk{{text-align:right;white-space:nowrap}}
.row .us{{text-align:right;white-space:nowrap;color:{b['muted']};font-size:{px(18.5, 'body')}}}
.row .both{{grid-column:2 / 4;text-align:right;white-space:nowrap}}
.units{{display:grid;grid-template-columns:1fr 60px 124px;column-gap:10px;padding:0 2px;margin-top:4px;
  {font('label')};font-weight:600;font-size:{px(12.5, 'label')};letter-spacing:.24em;color:{b['gold']}}}
.units span{{text-align:right}}
.step{{display:flex;gap:14px;font-size:{px(20.5, 'body')};line-height:{px(26.5, 'body')};margin-top:11px}}
.step i{{flex:0 0 26px;height:26px;border:1px solid {b['gold']};border-radius:50%;font-size:15px;
  line-height:24px;text-align:center;{font('label')};font-style:normal;color:{b['ink']};margin-top:1px}}
.notes{{position:absolute;left:56px;width:968px;border-radius:18px;background:rgba(120,92,58,.075);display:flex;align-items:center}}
.notes .lab{{flex:0 0 218px;text-align:center;{font('label')};font-weight:600;font-size:{px(18, 'label')};letter-spacing:.28em;
  text-transform:uppercase;line-height:30px}}
.notes .bar{{width:1px;align-self:stretch;margin:20px 0;background:rgba(60,45,30,.25)}}
.notes ul{{list-style:none;padding:16px 70px 16px 26px;font-size:{px(19.5, 'body')};line-height:{px(29, 'body')}}}
.notes li:before{{content:'•';color:{b['gold']};margin-right:12px}}
.foot{{{font('label')};font-size:{px(15, 'label')};letter-spacing:.3em;text-transform:uppercase;color:{b['muted']}}}
.pill{{display:inline-block;border:1px solid {b['gold']};border-radius:40px;padding:9px 30px 8px 34px;{font('label')};
  font-weight:600;font-size:{px(17, 'label')};letter-spacing:.34em;text-transform:uppercase;color:{b['ink']}}}
.badges{{position:absolute;left:60px;width:960px;display:flex;justify-content:center}}
.badge{{flex:1;display:flex;align-items:center;justify-content:center;gap:14px;padding:0 10px}}
.badge+.badge{{border-left:1px solid rgba(60,45,30,.22)}}
.badge b{{display:block;{font('label')};font-weight:600;font-size:{px(17, 'label')};letter-spacing:.2em;text-transform:uppercase;
  text-align:left;white-space:nowrap}}
.badge em{{display:block;{font('italic')};font-size:{px(19, 'italic')};color:{b['muted']};text-align:left;white-space:nowrap}}
.swipe{{{font('label')};font-weight:600;font-size:{px(16, 'label')};letter-spacing:.3em;text-transform:uppercase;
  display:flex;align-items:center;justify-content:center;gap:16px}}
"""


def page(bg, body):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{css(bg)}</style></head><body>{body}</body></html>'


def ingredient_row(item):
    """[name, UK, US] -> name | UK | US. Counts and 'to finish' (UK == US) span both columns."""
    name, uk, us = (item + [item[1]])[:3] if len(item) == 2 else item
    if uk == us:
        return f'<div class="row"><span>{esc(name)}</span><span class="both">{esc(uk)}</span></div>'
    return f'<div class="row"><span>{esc(name)}</span><span class="uk">{esc(uk)}</span><span class="us">{esc(us)}</span></div>'


def card(c, r, photo, bg):
    t1, t2 = r['title']
    base = ''.join(ingredient_row(x) for x in r['base'])
    sauce = ''.join(ingredient_row(x) for x in r['sauce'])
    steps = ''.join(f'<div class="step"><i>{i}</i><span>{esc(s)}</span></div>' for i, s in enumerate(r['method'], 1))
    notes = ''.join(f'<li>{esc(n)}</li>' for n in r['notes'])
    return f"""
<div class="abs kicker fit1" style="top:46px">{esc(c['series'])}</div>
<div class="abs num" style="top:78px;font-size:{px(84, 'num')};line-height:100px">{esc(r['n'])}</div>
<div class="abs title fit1" style="top:180px;font-size:{px(58, 'display')}">{esc(t1)}</div>
<div class="abs title fit1" style="top:242px;font-size:{px(58, 'display')}">{esc(t2)}</div>
<div class="abs tag fit1" style="top:316px;font-size:{px(27, 'italic')};padding:0 90px">{esc(r['tagline'])}</div>
<div class="photo" style="top:358px;height:486px;background-image:url('{photo}');background-position:center 52%"></div>
<div class="box" style="position:absolute;left:62px;top:856px;width:436px;height:360px">
  <div style="display:flex;justify-content:space-between;align-items:baseline"><span class="h">Ingredients</span>
  <span class="serves">{esc(c['serves'])}</span></div>
  <div class="units"><span></span><span>UK</span><span>US</span></div>
  <div style="margin-top:1px">{base}</div>
  <div class="sub">{html.escape(r.get('sauce_label', 'Sauce & garnish'))}</div>{sauce}
</div>
<div style="position:absolute;left:528px;top:866px;width:1px;height:340px;background:rgba(60,45,30,.22)"></div>
<div class="box" style="position:absolute;left:556px;top:858px;width:464px;height:356px">
  <div class="h">Method</div>{steps}
</div>
<div class="notes box" style="top:1228px;height:136px"><div class="lab">{esc(c.get("tips_label", "Quick Tips")).replace(" ", "<br>", 1)}</div><div class="bar"></div><ul>{notes}</ul></div>
<div class="abs foot" style="top:1392px">{esc(BRAND['handle'])}</div>"""


def cover(c, photo, bg):
    cv = c['cover']
    badges = ''.join(f'<div class="badge">{icon(m["icon"], bg)}<div><b>{esc(m["main"])}</b><em>{esc(m["sub"])}</em></div></div>'
                     for m in cv['meta'])
    arrow = (f'<svg width="46" height="16" viewBox="0 0 46 16" fill="none" stroke="{BRAND["ink"]}" stroke-width="1.6" '
             f'stroke-linecap="round" stroke-linejoin="round"><path d="M2 8h41M36 2l7 6-7 6"/></svg>')
    return f"""
<div class="photo" style="top:560px;height:880px;background-image:url('{photo}');background-size:110% auto;background-position:center 72%;
  -webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 170px,#000 100%);-webkit-mask-composite:source-over"></div>
<div class="abs kicker" style="top:58px">{esc(BRAND['name'])}</div>
<div class="abs num" style="top:92px;font-size:{px(124, 'num')};line-height:136px">{esc(cv['number'])}</div>
<div class="abs title fit1" style="top:232px;font-size:{px(86, 'display')};letter-spacing:.05em;text-transform:uppercase">{esc(cv['title'])}</div>
<div class="abs script fit1" style="top:330px;font-size:{px(66, 'script')};line-height:84px">{esc(cv['script'])}</div>
<div class="abs" style="top:430px"><span class="pill">{esc(cv['label'])}</span></div>
<div class="abs tag fit1" style="top:500px;font-size:{px(27, 'italic')}">{esc(cv['subtitle'])}</div>
<div class="badges" style="top:560px">{badges}</div>
<div class="abs swipe" style="top:1338px">{esc(cv['swipe'])}{arrow}</div>
<div class="abs foot" style="top:1394px">{esc(BRAND['handle'])}</div>"""


def closing(c, th, bg):
    cl = c['closing']
    n = len(c['recipes'])                 # 10 cards: 2 rows of 5 (unchanged); 11-12 cards: 2 rows of 6 (omelette post, D28)
    cols = 5 if n <= 10 else -(-n // 2)
    gap = 18 if cols == 5 else 14
    tw = 178 if cols == 5 else (964 - (cols - 1) * gap) // cols
    iw, rgap, dy = tw, 34, 0
    if n > 12:                            # 13-15 cards (cookie post, D45): 3 rows of 5, smaller photos, full-width names
        cols, gap = 5, 16
        tw = (964 - (cols - 1) * gap) // cols
        iw, rgap, dy = 150, 20, 100
    tiles = ''.join(
        f"""<div style="width:{tw}px;text-align:center"><div style="width:{iw}px;height:{iw}px;border-radius:16px;margin:0 auto;
        background:url('{th[r['n']].as_uri()}') center/cover"></div>
        <div class="num" style="font-size:{px(22, 'num')};margin-top:10px">{esc(r['n'])}</div>
        <div class="fit1" style="font-size:{px(19, 'body')};line-height:23px;white-space:nowrap">{esc(r['short'])}</div></div>"""
        for r in c['recipes'])
    bookmark = (f'<svg width="34" height="44" viewBox="0 0 34 44"><path d="M3 2h28v39L17 31 3 41z" fill="none" '
                f'stroke="{BRAND["ink"]}" stroke-width="2.4" stroke-linejoin="round"/></svg>')
    return f"""
<div class="abs kicker fit1" style="top:66px">{esc(c['series'])}</div>
<div class="abs script fit1" style="top:118px;font-size:{px(58, 'script')};line-height:76px">{esc(cl['heading'])}</div>
<div style="position:absolute;left:58px;top:250px;width:964px;display:flex;flex-wrap:wrap;gap:{rgap}px {gap}px">{tiles}</div>
<div class="abs" style="top:{860 + dy}px;display:flex;justify-content:center"><div style="width:90px;height:1px;background:{BRAND['ink']};opacity:.55"></div></div>
<div class="abs" style="top:{930 + dy}px;display:flex;justify-content:center;align-items:center;gap:22px">{bookmark}
  <span class="title" style="font-size:{px(44, 'display')}">{esc(cl['save'])}</span></div>
<div class="abs tag" style="top:{1040 + dy}px;font-size:{px(30, 'italic')}">{esc(cl['share'])}</div>
<div class="abs script" style="top:{1150 + dy * 3 // 4}px;font-size:{px(46, 'script')}">Follow {esc(BRAND['handle'])}</div>
<div class="abs tag" style="top:{1222 + dy * 3 // 4}px;font-size:{px(30, 'italic')}">{esc(cl['follow'])}</div>
<div class="abs foot" style="top:1392px">{esc(BRAND['name'])}</div>"""


FIT_JS = r"""
() => {
  const warn = [];
  document.querySelectorAll('.fit1').forEach(el => {
    el.style.whiteSpace = 'nowrap';
    let fs = parseFloat(getComputedStyle(el).fontSize), n = 0;
    const max = el.classList.contains('abs') ? 1080 - 120 : el.parentElement.clientWidth;
    const width = () => { const r = document.createRange(); r.selectNodeContents(el); return r.getBoundingClientRect().width; };
    while (width() > max && n < 40) { fs *= 0.97; el.style.fontSize = fs + 'px'; n++; }
    if (n) warn.push('shrunk one-line text: ' + el.textContent.trim().replace(/\s+/g, ' ').slice(0, 40) + ' x' + n);
  });
  document.querySelectorAll('.badges').forEach(el => {
    if (el.scrollWidth > el.clientWidth + 1) warn.push('BADGES TOO WIDE');
  });
  document.querySelectorAll('.box').forEach(el => {
    let n = 0;
    while (el.scrollHeight > el.clientHeight + 1 && n < 25) {
      el.querySelectorAll('.row,.step,li,.notes ul').forEach(x => {
        const s = getComputedStyle(x); x.style.fontSize = parseFloat(s.fontSize) * 0.97 + 'px';
        if (s.lineHeight !== 'normal') x.style.lineHeight = parseFloat(s.lineHeight) * 0.97 + 'px';
      });
      n++;
    }
    if (n) warn.push('shrunk box text x' + n + ': ' + el.textContent.trim().replace(/\s+/g, ' ').slice(0, 30));
    if (el.scrollHeight > el.clientHeight + 1) warn.push('STILL OVERFLOWS: ' + el.textContent.trim().replace(/\s+/g, ' ').slice(0, 30));
  });
  return warn;
}"""


def render(content_path, theme=None, only=None, outdir=None):
    global T
    from playwright.sync_api import sync_playwright
    T = THEMES[theme or BRAND['theme']]
    c = json.loads(Path(content_path).read_text())
    photo_dir = ROOT / c['photos']
    outdir = Path(outdir or ROOT / 'slides' / Path(content_path).stem)
    outdir.mkdir(parents=True, exist_ok=True)
    bg = background_colour([photo_dir / r['photo'] for r in c['recipes']])
    tmp = Path(tempfile.mkdtemp())
    th = thumbs(c['recipes'], photo_dir, tmp)
    pages = [('01_cover', lambda: cover(c, (photo_dir / c['cover']['photo']).as_uri(), bg))]
    for i, r in enumerate(c['recipes'], 2):
        pages.append((f'{i:02d}_{Path(r["photo"]).stem[3:]}', lambda r=r: card(c, r, (photo_dir / r['photo']).as_uri(), bg)))
    pages.append((f'{len(pages) + 1:02d}_closing', lambda: closing(c, th, bg)))
    if only:
        pages = [pg for k, pg in enumerate(pages, 1) if k in only]
    files, warnings = [], {}
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = br.new_page(viewport={'width': W, 'height': H}, device_scale_factor=1)
        for name, body in pages:
            f = tmp / f'{name}.html'
            f.write_text(page(bg, body()))
            pg.goto(f.as_uri())
            pg.evaluate('document.fonts.ready')
            pg.wait_for_timeout(150)
            w = pg.evaluate(FIT_JS)
            if w:
                warnings[name] = w
            out = outdir / f'{name}.png'
            pg.screenshot(path=str(out), full_page=False)
            files.append(out)
        br.close()
    if not only:
        sheet = Image.new('RGB', (4 * 270, 3 * 360), 'white')
        for i, f in enumerate(files):
            sheet.paste(Image.open(f).convert('RGB').resize((270, 360), Image.LANCZOS), ((i % 4) * 270, (i // 4) * 360))
        sheet.save(outdir / 'contact_sheet.jpg', quality=90)
    print(f"theme {theme or BRAND['theme']} ({T['about']}) | background {bg} | slides {len(files)} -> {outdir}")
    for k, v in warnings.items():
        print(' ', k, '|', '; '.join(v))
    return files


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('content')
    ap.add_argument('--theme', default=None, choices=sorted(THEMES))
    ap.add_argument('--only', default=None, help='slide numbers, e.g. 1,2,12')
    ap.add_argument('--out', default=None)
    a = ap.parse_args()
    render(a.content, a.theme, [int(x) for x in a.only.split(',')] if a.only else None, a.out)
