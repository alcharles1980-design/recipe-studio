"""Caption pack for a post: caption, 5 hashtags, alt text per slide, allergen line - built and checked.

  python tools/caption.py check content/<dish>_caption.json    # 0 FAIL needed (precheck runs this too)
  python tools/caption.py export content/<dish>_caption.json   # writes slides/<dish>/caption.txt, alt_text.txt, POSTING.md

The caption file holds only what a person writes (hook, intro, tips, save line, question, hashtags, alt text). The
flavour list and the allergen line are GENERATED from the recipe cards, so they cannot drift from the slides
(catalogue E100, E105). Rules (catalogue ids in brackets):
  - caption <= 2,200 characters (E104); the hook (first line) <= 125 characters, names the dish (E105)
  - at most 5 hashtags in the whole caption, lower-case letters and digits, no repeats (E102)
  - alt text for every slide, <= 100 characters, naming the dish and, on a card, its flavour; cards say "recipe card"
    (E103)
  - a save line and a send/share line, and a question (E107); no claims the post cannot back (E106)
Instagram facts behind the limits: docs/INSTAGRAM_RULES.md.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from validate import ALCOHOL  # noqa: E402  (one alcohol list for the cards and the caption)
CAPTION_MAX = 2200          # Instagram caption limit
HOOK_MAX = 125              # shown before "more" in the feed
ALT_MAX = 100               # the app's limit is unpublished (API: 1,000); 100 is the most conservative figure quoted
HASHTAG_MAX = 5             # Instagram's limit since Dec 2025
# claims a recipe post cannot back without testing or lab work (E106)
BANNED = ['kitchen-tested', 'tested recipe', 'tried and tested', 'healthy', 'guilt-free', 'guilt free', 'sugar-free',
          'keto', 'gluten-free', 'vegan', 'vegetarian-friendly', 'best ever', 'authentic', 'guaranteed', 'foolproof',
          'clinically', 'superfood', 'detox']

# UK FSA's 14 allergens that can appear in desserts, plus gelatin and caffeine notes. First match per line wins.
ALLERGEN_RULES = [
    ('white chocolate', ['milk', 'soy']), ('chocolate', ['soy']), ('choc ', ['soy']), ('cocoa', []),
    ('coconut milk', []), ('buttermilk', ['milk']), ('butter', ['milk']), ('cream cheese', ['milk']),
    ('mascarpone', ['milk']), ('cream', ['milk']), ('milk', ['milk']), ('yogurt', ['milk']), ('yoghurt', ['milk']),
    ('cheese', ['milk']),
    ('pistachio', ['pistachio']), ('almond', ['almond']), ('hazelnut', ['hazelnut']), ('walnut', ['walnut']),
    ('pecan', ['pecan']), ('cashew', ['cashew']), ('macadamia', ['macadamia']), ('peanut', ['peanuts']),
    ('egg', ['eggs']), ('flour', ['gluten']), ('biscuit', ['gluten']), ('ladyfinger', ['gluten', 'eggs']),
    ('savoiardi', ['gluten', 'eggs']), ('sesame', ['sesame']), ('tahini', ['sesame']), ('soy', ['soy']),
]
CAFFEINE = ['espresso', 'coffee', 'matcha', 'cocoa', 'dark chocolate', 'milk chocolate', 'choc ']   # not white chocolate
                                                                                    # (no cocoa solids) - review r7 #1
NUTS = {'pistachio', 'almond', 'hazelnut', 'walnut', 'pecan', 'cashew', 'macadamia'}
# a dairy word after one of these is a plant product (coconut milk, almond milk, peanut butter) - review r7 note
PLANT = ['coconut', 'almond', 'oat', 'soy', 'rice', 'peanut', 'cashew', 'pistachio', 'hazelnut', 'walnut', 'macadamia']
DAIRY_ALWAYS = ['heavy cream', 'double cream', 'single cream', 'whole milk', 'cream cheese', 'mascarpone',
                'white chocolate', 'milk chocolate', 'butter,', 'unsalted butter', 'salted butter']


def load(path):
    cap = json.loads(Path(path).read_text())
    content = json.loads((ROOT / cap['content']).read_text())
    return cap, content


def allergens(content):
    """{allergen: [flavour short names]} plus 'caffeine' and 'gelatin' from every list line of every card."""
    out = {}
    for r in content['recipes']:
        for name, *_ in r['base'] + r['sauce']:
            low = name.lower() + ' '
            hit = []                              # every rule that matches counts (peanut butter = peanuts, not milk)
            for key, tags in ALLERGEN_RULES:
                if key in low:
                    hit += [t for t in tags if t not in hit]
            if 'milk' in hit and any(p in low for p in PLANT) and not any(d in low for d in DAIRY_ALWAYS):
                hit.remove('milk')
            if any(c in low for c in CAFFEINE) and 'white chocolate' not in low:
                hit.append('caffeine')
            if any(a in low for a in ALCOHOL):
                hit.append('alcohol')
            if 'gelatin' in low:
                hit.append('gelatin')
            for t in hit:
                out.setdefault(t, [])
                if r['short'] not in out[t]:
                    out[t].append(r['short'])
    return out


def allergen_line(content):
    """The caption's allergen paragraph, written from the cards (never by hand)."""
    a = allergens(content)
    n = len(content['recipes'])
    def which(k):
        return 'every recipe' if len(a[k]) == n else ', '.join(a[k])
    parts = []
    if 'milk' in a:
        parts.append(f"milk ({which('milk')})")
    nuts = sorted(set(a) & NUTS)
    if nuts:
        parts.append('tree nuts - ' + ', '.join(f"{k} ({which(k)})" for k in nuts))
    for k in ('peanuts', 'eggs', 'gluten', 'sesame'):
        if k in a:
            parts.append(f"{k} ({which(k)})")
    if 'soy' in a:
        parts.append(f"soy in most chocolate ({which('soy')})")
    line = 'Allergens: ' + '; '.join(parts) + '.' if parts else 'Allergens: none of the 14 main allergens listed.'
    if 'gelatin' in a:
        line += ' Contains gelatin, so not vegetarian.' if len(a['gelatin']) == n else \
            f" Gelatin in {which('gelatin')} (not vegetarian)."
    if 'alcohol' in a:
        line += f" Alcohol: {which('alcohol')}."
    if 'caffeine' in a:
        line += f" Caffeine: {which('caffeine')}."
    return line + ' Check the labels of branded ingredients.'


def flavour_list(content):
    return '\n'.join(f"{i}. {r['short']}" for i, r in enumerate(content['recipes'], 1))


def caption_text(cap, content):
    blocks = [cap['hook'], cap['intro'], cap.get('flavours_heading', 'The flavours:') + '\n' + flavour_list(content)]
    if cap.get('tips'):
        blocks.append(cap.get('tips_heading', 'How to get it right:') + '\n' + '\n'.join(f'• {t}' for t in cap['tips']))
    blocks += [cap['save'], cap['question'], allergen_line(content)]
    if cap.get('ai_note'):
        blocks.append(cap['ai_note'])
    blocks.append(' '.join(cap['hashtags']))
    return '\n\n'.join(blocks)


def slides(content):
    d = ROOT / 'slides' / content['dish'].lower().replace(' ', '')
    return sorted(p.name for p in d.glob('[0-9][0-9]_*.png'))


def check(cap, content):
    """(fails, warns) with catalogue ids in the messages."""
    fails, warns = [], []
    text = caption_text(cap, content)
    dish = content['dish'].lower()
    if len(text) > CAPTION_MAX:
        fails.append(f'E104 caption {len(text)} characters (max {CAPTION_MAX})')
    if len(cap['hook']) > HOOK_MAX:
        fails.append(f"E105 hook {len(cap['hook'])} characters - only about {HOOK_MAX} show before 'more'")
    if dish not in cap['hook'].lower():
        fails.append(f"E105 hook does not name the dish '{content['dish']}' (people search for it)")
    tags = re.findall(r'#\w+', text)
    if len(tags) > HASHTAG_MAX:
        fails.append(f'E102 {len(tags)} hashtags (Instagram allows {HASHTAG_MAX})')
    for t in cap['hashtags']:
        if not re.fullmatch(r'#[a-z0-9]+', t):
            fails.append(f'E102 hashtag {t!r}: lower-case letters and digits only')
    if len(set(cap['hashtags'])) != len(cap['hashtags']):
        fails.append('E102 a hashtag is repeated')
    slug = '#' + re.sub(r'[^a-z0-9]', '', dish)
    if not any(t.startswith(slug) and t != slug for t in cap['hashtags']):
        warns.append(f'E102 no dish + recipe-kind hashtag (e.g. {slug}recipe) - two generic tags waste one of the five')
    names = slides(content)
    alt = cap.get('alt_text', {})
    for s in names:
        a = alt.get(s, '').strip()
        if not a:
            fails.append(f'E103 no alt text for {s}')
            continue
        if len(a) > ALT_MAX:
            fails.append(f'E103 alt text for {s} is {len(a)} characters (keep to {ALT_MAX})')
        if dish not in a.lower():
            fails.append(f"E103 alt text for {s} does not name the dish ('{content['dish']}')")
    for k in alt:
        if k not in names:
            fails.append(f'E103 alt text for a slide that does not exist: {k}')
    meta = content.get('cover', {}).get('meta', [])
    times = [m['main'] for m in meta if re.search(r'\d', m.get('main', '')) and 'recipe' not in m.get('main', '').lower()]
    cover_alt = alt.get(names[0], '') if names else ''
    if times and not all(t.lower() in cover_alt.lower() for t in times):
        warns.append(f"E103 cover alt text leaves out the cover's time ({', '.join(times)}) - no other text gives it")
    cards = names[1:1 + len(content['recipes'])]
    for s, r in zip(cards, content['recipes']):
        a = alt.get(s, '').lower()
        words = [w for w in re.findall(r'[a-z]+', r['short'].lower()) if len(w) > 3]
        if a and words and not any(w in a for w in words):
            fails.append(f"E103 alt text for {s} does not name its flavour ('{r['short']}')")
        if a and 'recipe card' not in a:
            warns.append(f"E103 alt text for {s} does not say it is a recipe card (screen-reader users miss the text)")
    low = text.lower()
    for b in BANNED:
        if b in low:
            fails.append(f"E106 claim the post cannot back: '{b}'")
    if 'save' not in cap['save'].lower() or not re.search(r'\b(send|share)\b', cap['save'].lower()):
        fails.append('E107 the save line must ask people to save AND to send or share (saves and sends drive reach)')
    if '?' not in cap['question']:
        fails.append('E107 the question line has no question')
    if 'gelatin' in allergens(content) and 'not vegetarian' not in low:
        fails.append('E100 gelatin in the recipes but the caption does not say "not vegetarian"')
    return fails, warns


def posting_md(cap, content):
    names = slides(content)
    return '\n'.join([
        f"# Posting checklist: {content['series']}", '',
        'Post from the Instagram app: the official API cannot publish a 12-slide 3:4 carousel (max 10 items, 4:5).', '',
        f"0. Save the {len(names)} slide PNGs to the phone's gallery (from the chat's file cards or Hugging Face "
        "recipe/posts/<dish>/). Saved files can list in reverse order - go by the number at the start of each name.",
        f"1. Tap + -> Post -> the select-multiple icon, then tap the slides in order, {names[0]} first and {names[-1]} "
        "last (the number on each thumbnail is its place). Before Next, check the preview is 3:4, not cropped "
        "(tap the expand icon if it shows 4:5 or square): a 4:5 crop cuts the header line and the @ handle.",
        '2. Caption: paste the whole of caption.txt (it already holds the 5 hashtags and the allergen line).',
        '3. Advanced settings -> Accessibility -> Write alt text: for each slide paste the text line under its file '
        'name in alt_text.txt (not the file name).',
        '4. **AI label: ON.** On the last screen before Share (or under Advanced settings, depending on the app '
        'version) turn on the AI label ("Add AI label" / "Label as made with AI"). Check it is on before you tap '
        'Share - required for photorealistic AI images (E101).',
        '5. Optional: location; music only from Meta\'s Sound Collection (business accounts), kept quiet.',
        '6. Share. Then reply to early comments.',
        '7. Record the post link and date in HANDOVER.md; insights after 48 hours (saves, shares, reach).', ''])


def alt_text_file(cap, content):
    """alt_text.txt: the slide's file name on its own line, then the text to paste (E103)."""
    return '\n'.join(f'{s}\n{cap["alt_text"][s]}\n' for s in slides(content))


def main(argv):
    if len(argv) < 2 or argv[0] not in ('check', 'export'):
        print(__doc__)
        return 2
    cap, content = load(argv[1])
    fails, warns = check(cap, content)
    for f in fails:
        print('FAIL', f)
    for w in warns:
        print('WARN', w)
    text = caption_text(cap, content)
    ntags, nalt, nhook = len(re.findall(r'#\w+', text)), len(cap.get('alt_text', {})), len(cap['hook'])
    print(f'{len(fails)} FAIL, {len(warns)} WARN; caption {len(text)} characters, hook {nhook}, {ntags} hashtags, '
          f'{nalt} alt texts')
    if argv[0] == 'export' and not fails:
        d = ROOT / 'slides' / content['dish'].lower().replace(' ', '')
        (d / 'caption.txt').write_text(text + '\n')
        (d / 'alt_text.txt').write_text(alt_text_file(cap, content))
        (d / 'POSTING.md').write_text(posting_md(cap, content))
        print(f'wrote {d.relative_to(ROOT)}/caption.txt, alt_text.txt, POSTING.md')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
