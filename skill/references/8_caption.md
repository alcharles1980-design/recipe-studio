# 8. Caption pack: caption, hashtags, alt text, allergens, posting

Everything that goes with the slides. One file per post, `content/<dish>_caption.json`; the tool
`tools/caption.py` builds the caption from it, checks it, and writes the paste-ready files. `tools/precheck.py` runs
the same checks, so a post cannot pass with a broken caption. Errors to avoid: catalogue E100-E107.

## 8.1 What the person writes, and what is generated
| Part | Written or generated | Rule |
|---|---|---|
| `hook` (first line) | written | names the dish as people search it ("10 Panna Cotta Variations"); under 125 characters (only about 125 show before "more"); one emoji at most |
| `intro` | written | one line: what the cards give (UK + US measures, serves) |
| flavour list | **generated** from the cards' `short` names, in order | never typed (E105) |
| `tips` | written | 3-4 save-worthy points written from the cards' own steps and tips, keeping their alternatives and hedges (E108) |
| `save` | written | asks to save AND to send/share - saves and sends are among Instagram's strongest ranking signals (E107) |
| `question` | written | one question ("Which one would you make first?") |
| allergen line | **generated** from every list line (UK FSA 14 allergens + gelatin + caffeine, incl. dark chocolate and cocoa; alcohol) | never typed (E100); every matching rule counts; plant milks are not dairy; "not vegetarian" when gelatin is in |
| `ai_note` | written | "Photos are AI-generated." (the AI label toggle is still required, E101) |
| `hashtags` | written | at most 5 in the whole caption, lower case, specific: dish, dish + recipe kind, dessert kind, method, cuisine (E102) |
| `alt_text` | written, one per slide file | up to 100 characters; dish + flavour + sauce + garnish as the photo shows it; cards end "Recipe card."; the cover's includes its time badge (E103) |

## 8.2 Limits and the facts behind them (docs/INSTAGRAM_RULES.md has sources)
- Caption: 2,200 characters (E104). About 125 characters show before "more".
- Hashtags: 5 per post or Reel since December 2025, wherever they sit.
- Alt text: Meta documents 1,000 characters for the API's `alt_text`; the app's limit is unpublished, and 100 is the
  most conservative figure quoted, so we keep to 100.
- The official publishing API takes at most 10 carousel items at 4:5 to 1.91:1, so a 12-slide 3:4 post is posted by
  hand in the app (which also allows the AI-label toggle).
- Music on a business account: only Meta's Sound Collection (the licensed library is for personal use).

## 8.3 Words not to use (E106)
No claim the post cannot back: "healthy", "guilt-free", "foolproof", "kitchen-tested", "authentic", diet labels
("gluten-free", "keto", "vegan", "sugar-free"). The list is `BANNED` in `tools/caption.py`; add to it when a review
finds another.

## 8.4 Steps
1. Write `content/<dish>_caption.json` (copy the panna cotta one; change `content`, hook, intro, tips, hashtags, alt
   text). Write alt text from the photos cropped at 2x, not from the recipe.
2. `python tools/caption.py check content/<dish>_caption.json` -> 0 FAIL, 0 WARN (or the warning accepted with a
   reason in the content file's `accepted_warnings`).
3. `python tools/precheck.py content/<dish>.json` -> PASS; it also writes `slides/<dish>/caption.txt`,
   `alt_text.txt` and `POSTING.md` (the posting steps, with "AI label: ON").
4. The independent review covers the caption pack (section F of `review/INDEPENDENT_REVIEW.md`).
5. Deliver to Albert: the caption to paste, the alt text list, the posting steps.
