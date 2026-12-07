# Per-post checklist

Every post must pass all of these before Albert gets it. Items marked (auto) are already done by the code.

## 1. Plan
- [ ] One dish, N variations (default 10), every flavour different, a mix of classic and modern.
- [ ] One base recipe; each variation changes one or two ingredients plus its own sauce and garnish.
- [ ] Each flavour's look: dessert colour, sauce colour, garnish, distinct from the others on the closing grid.

## 2. Recipes (content/<dish>.json)
- [ ] Base ratio checked (for panna cotta: gelatin 1.1-1.4% of the base, validator 1.0-1.45%, so it turns out of a 120 ml mould;
      less with chocolate, a little more with fruit purée).
- [ ] Grams, servings, °C with °F, 5 method steps, a sauce & garnish list, 3 useful Quick Tips.
- [ ] Food-science traps handled: raw pineapple / kiwi / papaya / fig / fresh ginger stop gelatin setting (cook them
      or leave them out); acidic purées go in after the cream cools a little; chocolate firms the set.
- [ ] Taglines all different (the reference post repeated one five times).
- [ ] Short name for each flavour (closing grid).

## 3. Photos (jobs/)
- [ ] House style only (`jobs/house_style.py`): cream seamless background, 35-degree view, gold-rim plate, dome,
      sauce pool, small garnish; cover = whole dessert, no spoon, no bite.
- [ ] One master photo (flavour 01) + edits for the rest, so plate, light and angle match.
- [ ] Review the contact sheet: right colour, no vanilla specks where they should not be, garnish reads correctly,
      no extra objects (spoons, cameras, hands). Redo single flavours with another seed if needed (~15 s each).
- [ ] Copy the approved set to `assets/<dish>/` as JPEG (`01_x.jpg` ... `10_x.jpg`, `cover.jpg`).

## 4. Slides (render.py)
- [ ] (auto) 1080 x 1440, background sampled from the photos, theme A fonts.
- [ ] (auto) Cover: brand kicker, number, dish, "Variations", Recipe Cards pill, Easy / time / cards badges, swipe cue.
- [ ] (auto) Layout warnings: none, or only small shrinks. Fix any "STILL OVERFLOWS".
- [ ] Look at every slide: numbers match the caption, nothing under the bottom-right corner (Instagram's sound icon).

## 5. Caption (built: `skill/references/8_caption.md`, `tools/caption.py`)
- [ ] First line: dish name as people search it ("10 Panna Cotta Variations" + one emoji).
- [ ] One-line hook; the flavour list exactly as on the slides; 3-4 technique points; "Save this for later";
      a question ("Which one would you make first?").
- [ ] Up to 5 hashtags (Instagram's hard limit since Dec 2025): dish, dish + recipe kind, dessert kind, method, cuisine
      (same scheme as skill/references/8_caption.md; no brand tag - it has no search value).

## 6. Accessibility and posting
- [ ] Alt text for every slide (what the photo shows + the dish name).
- [ ] AI label ON when posting (photorealistic AI images; unlabeled posts lose recommendations from 2 Dec 2026).
- [ ] Cover first; optional location and instrumental music (keep text clear of the sound icon).

## 7. Final QA
- [ ] Proofread every slide and the caption; quantities add up; no repeated flavour; caption matches slides.
- [ ] Slides backed up (`recipe/posts/<dish>/` on Hugging Face); content file and assets committed and pushed.
