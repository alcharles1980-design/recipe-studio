# Recipe Studio

Albert's pipeline for the recipe Instagram account: name a dish, get a finished carousel post
(cover, ten recipe cards, closing slide, caption, hashtags, alt text). This repo holds the photo
pipeline today; the slide layouts, recipe writer and caption template follow.

## House photo style (chosen 7 Dec 2026)

- **Format** (from the reference post Albert chose): seamless plain warm ivory-cream background and
  tabletop of the same colour, no props; camera about 35 degrees above the table; the plate a wide
  oval centred and filling about 85% of the frame width; soft diffused daylight from the upper left;
  the dessert standing in a wide glossy pool of sauce; a small, precise garnish on top.
- **Our plating**: a smooth dome, on a wide shallow ivory porcelain coupe plate with a thin gold rim.
- **Covers**: the whole dessert, untouched - **no spoon, no bite taken**.
- **Look**: hyper-real, Michelin-style restraint, but a garnish a home cook can copy.
- Sizes: recipe card photo 1792 x 896 (2:1); cover 1440 x 1152 (5:4).

All prompt wording lives in `jobs/house_style.py`; every dish builds on it, so posts match.

## How a set is made

1. **Main photo** (flavour 01) and **cover options**: Z-Image-Turbo (Tongyi-MAI, Apache 2.0),
   9 steps, about 7 s each on an A100.
2. **The other nine flavours**: Qwen-Image-Edit-2511 (Apache 2.0) with the Lightning 8-step LoRA
   (lightx2v, Apache 2.0) edits the retouched clean base, so plate, light and angle stay identical. About 14 s
   each at full size.
3. A full set (3 main candidates, 4 covers, 9 edits) runs in about 4-5 minutes, roughly $0.20.

Both models are licensed for commercial use. Instagram requires the AI label on photorealistic AI
images (from 2 Dec 2026), so every post is published with it switched on.

## Run it

Needs the Hugging Face token at `~/.cache/huggingface/token` (restore it with the lab's key
handoff, see `quant-research-lab` docs/RESOURCES.md). Jobs run on Hugging Face Jobs, billed per
minute; runs above $1 need Albert's approval.

```bash
cd jobs
python spec_pannacotta.py pannacotta_v2.json            # write a spec (masters, covers, edits)
python launch.py launch pannacotta_v2 studio_job.py 900 a100-large pannacotta_v2.json
python launch.py status JOB_ID ; python launch.py logs JOB_ID
python launch.py fetch pannacotta_v2 ../results          # PNGs land in results/<tag>/{masters,covers,edits}
python sheet.py OUT.jpg COLS W H FILES...                 # contact sheet for review
```

- `jobs/studio_job.py` - the GPU job: reads `recipe/<tag>.json`, makes masters and covers, then edits.
- `jobs/launch.py` - upload script + spec to the private dataset `Greattests/qrl-exp0070-job`
  (folder `recipe/`), start the job, watch it, fetch outputs.
- `jobs/house_style.py` - the house style prompts and sizes.
- `jobs/spec_pannacotta.py` - the first dish: ten panna cotta flavours.
- `jobs/gen_test*.py` - the look tests that led to the house style (kept for reference).

## Test and review (every post)

`python -m pytest -q tests/`, then `python tools/precheck.py content/<dish>.json` (must PASS), then an independent
agent reviews with `review/INDEPENDENT_REVIEW.md` and writes `reviews/<dish>_<date>.md`. See `skill/references/7_review.md`.

## Check the content

`python tools/validate.py content/pannacotta.json` - FAIL must be fixed, WARN must be read. Rules:
`skill/references/2-4`.

## Slides (the carousel)

`python render.py content/pannacotta.json` writes `slides/pannacotta/`: `01_cover.png`, `02`-`11` recipe cards,
`12_closing.png` (1080 x 1440, 3:4 - Instagram's native portrait shape and the exact profile-grid tile) and
`contact_sheet.jpg`. It prints a warning for any text that had to shrink or still overflows.

- Brand: **Easy Recipes Made Simple**, **@easy_recipes_simple** (Albert, 7 Dec 2026); settings in `BRAND` in `render.py`.
- Fonts: Playfair Display (titles, numbers) and EB Garamond (text), both SIL Open Font Licence, in `fonts/`.
- Card: series kicker, italic number, two-line title, tagline, photo band, Ingredients (base + sauce & garnish, with
  servings) beside a 5-step Method, a Quick Tips panel (three tips), the handle.
- Cover: brand kicker, big number, dish in capitals, "Variations", subtitle, the cover photo fading up from the bottom.
- Closing: "Which one will you make first?", a 5 x 2 grid of all ten, save / share / follow.
- The slide background is sampled from the photos' backdrop, so the photo blends in.
- Content file (`content/<dish>.json`): cover text, ten recipes (title, short name, tagline, base, sauce, method,
  notes, photo), closing text. Grams, with °C and °F; UK spelling.
- Slide PNGs are not in git (size); they are on Hugging Face `Greattests/qrl-exp0070-job`, `recipe/posts/<dish>/`.

## Prompt lessons so far

- Saying "not crossed" still gave crossed vanilla pods: leave out what you don't want rather than negating it.
- Mentioning camera hardware in the prompt can put cameras in the picture.
- "Finely chopped pistachio kernels" came out as peas; describe irregular chopped shards with skins.
- "A spoonful of ..." adds a spoon; say "a small dollop ... on top".
- Edit every flavour from the retouched clean base, never the vanilla master, or its specks carry over (E79, E62).
- Full and current prompt lessons: `skill/references/5_imagery.md` 5.5 and 5.5a; mistakes: `skill/references/0_errors.md`.

## Status (7 Dec 2026) - see HANDOVER.md for the full picture

- Photos: done for panna cotta. Approved set in `assets/pannacotta/` (where each photo came from: `assets/pannacotta/SOURCES.md`; cover = covers v3
  seed 23, chosen by Albert). Full-size PNGs: Hugging Face `Greattests/qrl-exp0070-job`, `recipe/outputs_pannacotta_v2_*`
  and `recipe/outputs_pannacotta_cover_v3_A.tar.gz` (`python jobs/launch.py fetch TAG results`).
- Slides: done (theme A, Quick Tips, cover badges); first post rendered in `slides/pannacotta/`.
- Next: caption, hashtags, alt text; generic spec builder for any dish; finish `skill/SKILL.md`.

## Learning loop and hand-over (D16, D17)
- `AGENTS.md` - start here (any agent or tool). `docs/WORKFLOW.md` - the runbook.
- `skill/errors.yaml` -> `skill/references/0_errors.md`: every mistake so far and its prevention rule.
  `python tools/errors.py checklist [stage] | review | ingest REVIEW | metrics | md | check`.
- `python tools/photo_check.py base IMG | post content/<dish>.json` - speck scanner (base gate, post aid).
- `python tools/prompts_doc.py` -> `docs/PROMPTS.md` (every prompt in use); `docs/LEARNINGS.md` (faster ways).
