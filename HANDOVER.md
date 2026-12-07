# Handover: start here

This repo is the working memory of the project. A new session (any AI) should be able to read this file, then
`DECISIONS.md`, then `skill/SKILL.md`, and carry on without asking Albert to repeat anything.

## 1. What this is

**Easy Recipes Made Simple** (Instagram **@easy_recipes_simple**) is Albert's new recipe account. Each post is a
carousel of recipe cards for one dish in many variations ("10 Panna Cotta Variations"). The goal is a skill where Albert
says a dish and gets everything needed to post: photos, slides, recipes, caption, hashtags, alt text.

Albert works from an Android phone, often by voice. Keep messages short, show contact sheets, put the standout first.

## 2. Status (7 Dec 2026)

| Part | State | Where |
|---|---|---|
| Photo house style | **Done, locked** | `jobs/house_style.py`, `DECISIONS.md` |
| Photo pipeline (HF GPU jobs) | **Done** for one dish | `jobs/studio_job.py`, `jobs/launch.py`, `jobs/spec_pannacotta.py` |
| Slide templates (cover, card, closing) | **Done, theme A chosen** | `render.py` |
| Recipe content | Panna cotta written, checked: 0 FAIL (7 Dec: mango made tinned, matcha °F added, chocolate set_note) | `content/pannacotta.json`, `dishes/pannacotta.md` |
| First post | **Rendered; review 1 FAIL (24 findings), review 2 FAIL (15), review 3 FAIL (1 MAJOR + 11 MINOR), review 4 PASS (10 MINOR); 7 of those polished, confirmation review 5 running** | `slides/pannacotta/`, `reviews/` |
| Caption, hashtags, alt text | **Next** | to build: `content/<dish>.json` fields + a caption writer |
| Skill (dish -> post) | **v0.2: sections 0-8 + reference files** | `skill/SKILL.md`, `skill/references/1-6`, `dishes/` |
| Content checker | **Done** (ratios, formats, °F, US measures, lists vs method, enzyme fruits) | `tools/validate.py` |
| UK + US measures | **Done** (D14): US column generated and checked | `tools/us_measures.py` |
| Post gate: tests + independent review | **Done** (D15) | `tests/`, `tools/precheck.py`, `review/INDEPENDENT_REVIEW.md`, `reviews/` |
| Generic spec builder (any dish) | To build | today `jobs/spec_pannacotta.py` is panna-cotta specific |

## 3. Next steps, in order

1. **Caption, hashtags, alt text** for the panna cotta post (format in `docs/CHECKLIST.md` section 5-6). Add them to
   the content file and write `slides/<dish>/caption.txt` and `alt_text.txt` from `render.py` or a small `post.py`.
2. **Generic dish pipeline**: one content file per dish that also holds the photo plan (base dessert, sauce, garnish
   per flavour), so `jobs/spec_from_content.py` can build the GPU spec for any dish. Panna cotta becomes the first file.
3. ~~Recipe writer rules~~ done in v0.2 (`skill/references/1-4`); add new dish ratios to `tools/validate.py` RULES.
4. **Finish the skill** (`skill/SKILL.md`) and re-propose it to Albert as an account skill after each big change.
5. Later: more dishes (tiramisu, cheesecake, mousse, crème brûlée...), a posting calendar, Reels.

## 4. Resume in a fresh workspace

```bash
# 1. this repo (private)
git clone https://github.com/alcharles1980-design/recipe-studio && cd recipe-studio
pip install --break-system-packages -r requirements.txt
# 2. headless Chrome for the slides: /usr/bin/google-chrome is used if present; otherwise `playwright install chromium`
#    and change executable_path in render.py
# 3. Hugging Face token (GPU jobs + storage). Never paste it into chat. Use the lab's key handoff:
#    clone alcharles1980-design/quant-research-lab, then follow its docs/RESOURCES.md:
#    Supabase connector SQL `select ops.key_handoff_mint('read');` then `python tools/resources.py restore --code CODE`
#    (needs ~/.config/aqa/public.env first - AQA's public anon key via the Supabase connector get_publishable_keys).
python render.py content/pannacotta.json          # re-render the post (needs assets/pannacotta/*.jpg - in git)
```

- Full-size photo PNGs and every job's outputs: Hugging Face dataset `Greattests/qrl-exp0070-job`, folder `recipe/`
  (`python jobs/launch.py fetch TAG results`). Rendered slides: `recipe/posts/<dish>/`. Code backup: `recipe/code/`.
- GPU: Hugging Face Jobs, `a100-large` ($2.50/h). Runs up to $1 may go ahead; above that ask Albert first.

## 5. Costs so far

About $1.70 of GPU time on 7 Dec 2026: five look tests (~$1.00), panna cotta set v1 + v2 (~$0.45), covers v3
(~$0.08). A full 10-flavour set costs about $0.20 (4-5 minutes on an A100).

## 6. Files

- `README.md` - pipeline, commands, prompt lessons.
- `DECISIONS.md` - every choice Albert made, dated. **Never change a decided thing without asking him.**
- `CLAUDE.md` - standing rules for every session.
- `docs/CHECKLIST.md` - the per-post checklist (what every post must have).
- `docs/INSTAGRAM_RULES.md` - platform rules checked on 7 Dec 2026 (sizes, hashtags, AI label), with sources.
- `docs/REFERENCE_FORMAT.md` - the reference post's format, in words (what we copied, what we improved).
- `docs/review/` - the contact sheets Albert chose from, in order.
- `skill/SKILL.md` + `skill/references/` - the skill (sections: concept, ingredients, quantities, method,
  imagery, content file); keep it in step with the code. The account copy is a .skill package built from this folder.
- `dishes/<dish>.md` - the dish brief (base formula, ratios with sources, flavour table).
- `tools/validate.py` - checks a content file before rendering.
- `tools/precheck.py` - the automated pre-post check (content + assets + render) -> `slides/<dish>/precheck.json`.
- `tests/test_checks.py` - proves the checks pass a good post and catch every known fault (`python -m pytest -q tests/`).
- `review/INDEPENDENT_REVIEW.md` - the brief for the independent reviewer agent; its reports go in `reviews/`.
