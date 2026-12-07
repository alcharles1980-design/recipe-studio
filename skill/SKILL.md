---
name: easy-recipes-post
description: Turn a dish name into a finished Easy Recipes Made Simple Instagram carousel (photos, recipe cards, slides) using Albert's recipe-studio repo.
---

# Easy Recipes Made Simple: dish -> Instagram carousel (v0.1, 7 Dec 2026)

Use when Albert names a dish for his recipe account (@easy_recipes_simple), e.g. "do tiramisu", "next post:
cheesecake", or asks to change the post format, photos or slides. The source of truth is the private repo
`alcharles1980-design/recipe-studio`: read its `HANDOVER.md`, `DECISIONS.md` and `CLAUDE.md` first, and update this
file there (`skill/SKILL.md`) whenever the process changes. Albert reads on his phone: short lines, contact sheets,
standout first.

## 0. Set up (once per workspace)
1. Attach and clone the repo (`add_repo` alcharles1980-design / recipe-studio, push access), `register_repo_root`.
2. `pip install --break-system-packages -r requirements.txt`; slides use `/usr/bin/google-chrome`.
3. Hugging Face token via the lab's key handoff (HANDOVER.md section 4). Never ask Albert to paste a key.

## 1. Plan the post
- N variations (default 10) of the dish, all different, mixing classic and modern. One base recipe; each variation
  swaps one or two ingredients and gets its own sauce and garnish.
- Each flavour needs a distinct look (dessert colour, sauce colour, garnish) so the closing grid reads well.
- Tell Albert the flavour list in one message before spending on photos if the dish is new.

## 2. Write the recipes -> `content/<dish>.json`
- Same structure as `content/pannacotta.json`: series, serves, cover (number, title, script, label, subtitle,
  meta badges: Easy / time / N recipes, swipe), recipes (n, photo, title [2 lines], short, tagline, base, sauce,
  method [5 steps], notes [3] = the Quick Tips panel), closing.
- Grams, °C with °F, UK spelling. Check the ratios and food-science traps (docs/CHECKLIST.md section 2).
- Hands-on time and setting/chilling time go in the cover's time badge.

## 3. Make the photos (Hugging Face GPU, house style)
- House style is locked (`jobs/house_style.py`, DECISIONS D4-D6): cream seamless background, 35-degree view,
  smooth dome (or the dish's natural shape) on the gold-rim coupe plate, sauce pool, small garnish; cover = whole
  dessert, no spoon, no bite.
- Write a spec (copy `jobs/spec_pannacotta.py`): master = flavour 01 at 1792 x 896 (3 seeds), covers at 1440 x 1152
  (4 seeds), edits = the other flavours from the master (dessert look, sauce, garnish), Lightning 8 steps.
- `python jobs/launch.py launch TAG jobs/studio_job.py 900 a100-large SPEC.json` (about $0.20; cap 15 min = $0.63).
- Fetch, build a contact sheet (`jobs/sheet.py`), check every flavour; redo single flavours with another seed.
- Prompt lessons: README "Prompt lessons so far" (don't negate - leave things out; no camera words; describe
  chopped nuts as irregular shards; "dollop", never "spoonful").
- Send Albert the set and the cover options; he picks the cover. Save the approved set as JPEG in `assets/<dish>/`.

## 4. Render the slides
- `python render.py content/<dish>.json` -> `slides/<dish>/` (12 PNGs at 1080 x 1440 + contact sheet). Theme A
  (Playfair Display + EB Garamond) is Albert's choice (D11); B-D exist only as options.
- Fix any "STILL OVERFLOWS" warning by shortening text in the content file, not by shrinking the design.
- Look at every slide. Upload slides to Hugging Face `recipe/posts/<dish>/`.

## 5. Caption, hashtags, alt text (to build next)
- Caption and hashtag rules: docs/CHECKLIST.md section 5 (max 5 hashtags). Alt text per slide: section 6.

## 6. Deliver
- Send the contact sheet, the cover and one card; then all slides as files when Albert wants to post.
- Remind him: AI label ON when posting.
- Commit content, assets and docs; push. Add any new decision to DECISIONS.md and any new lesson to README.

## Keep this skill current
After each change Albert approves, update this file in the repo, push, and offer him the updated skill card so his
account copy stays in step.
