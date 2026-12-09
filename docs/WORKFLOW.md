# Runbook: dish -> finished, reviewed post


## Pick up and hand off (skill Section S)
- New chat or restart: `python tools/session.py start` (read-only), then HANDOVER section 0 "Now".
- One post: `python tools/session.py status <dish>` -> each stage and the next action.
- Before stopping: rewrite HANDOVER "Now"; `python tools/session.py end` until HAND-OFF READY.
- Every GPU launch is logged to `jobs/JOBS.tsv` by `jobs/launch.py`; `start` lists the unfetched ones.

**Order:** the recipe plan comes first and drives the photos (flavour table, garnish from the render list); the photos
come next; then the cards are written from the plan and checked against the photos. If a good photo shows a garnish
the recipe can really make, the card's words may follow the photo (LEARNINGS) - never leave them disagreeing (E56).
**A second dish?** Answer HANDOVER open question 1 (house style for that dish) first, then copy `spec_pannacotta.py`
to `spec_<dish>.py`, set its master name, CLEAN prompt and FLAVOURS, and add the dish's RULES to `tools/validate.py`
(E03). `render.py`'s "Sauce & garnish" heading and the dome-shaped speck scan area assume a dessert with a sauce.

Exact commands in order, with what each step costs in time and money (measured on the panna cotta post, 7 Dec 2026).
The why behind each rule is in `skill/SKILL.md`; the mistakes to avoid are in `skill/references/0_errors.md`;
faster ways are in `docs/LEARNINGS.md`. Paths are relative to the repo root.

| Step | What | Time | Cost |
|---|---|---|---|
| 0 | Set up a fresh workspace | 5-10 min | - |
| 1 | Pre-flight + plan the dish | 20-40 min | - |
| 2 | Master photo + cover (GPU) | 5-8 min | about $0.15-0.30 |
| 3 | Clean base + retouch + speck check | 5 min + one short job | about $0.10 |
| 4 | All flavour photos in one batched job (2-3 seeds each) | 5 min | about $0.20 |
| 5 | Content file, US measures, validate | 30-60 min | - |
| 6 | Tests + precheck (renders the slides) | 1 min | - |
| 7 | Independent review (fresh agent) | 6-10 min per round | - |
| 8 | Fix, learn (update protocol), re-review | 10-30 min per round | photo retakes about $0.20 each |
| 9 | Docs, commit, upload, deliver | 10 min | - |

Panna cotta (the first post, while the process was being built) took 5 review rounds and about $3 of GPU in total.
With the catalogue and the render list the target is 1-2 rounds and under $1.

## 0. Set up (once per workspace)
```bash
git clone https://github.com/alcharles1980-design/recipe-studio && cd recipe-studio
pip install --break-system-packages -r requirements.txt     # + pyyaml, opencv-python-headless if missing
# Hugging Face token: the lab's key handoff (HANDOVER.md section 4). Never paste a key into chat.
python -m pytest -q tests/                                   # everything green before you start
```
After a workspace restart: background waits are gone (E125). Re-check `git status`, `results/`, and any job's status
before redoing anything.

## 1. Pre-flight and plan
```bash
python tools/errors.py checklist                    # read once: every lesson so far
python tools/errors.py checklist concept            # tick before the plan's gate
```
- Write `dishes/<dish>.md` (base formula with sourced ratios, serving form, flavour table: flavour, change to base,
  sauce, garnish, photo look). Garnishes from the render list (`skill/references/5_imagery.md` 5.5a).
- Add the dish's ratio ranges to `RULES` in `tools/validate.py` (E03).
- Send Albert the flavour list before spending on photos (one short message).

## 2. Master and cover photos
```bash
cd jobs
# write spec_<dish>.py from spec_pannacotta.py (house_style.master_prompt; FLAVOURS = the flavour table's photo plan)
python spec_<dish>.py <dish>_v1.json --masters-only           # masters + covers only (3-4 seeds each)
python launch.py launch <dish>_v1 studio_job.py 900 a100-large <dish>_v1.json   # 15 min cap = $0.63 worst case
python launch.py status JOB    # poll until COMPLETED (E121) - never fetch earlier
python launch.py fetch <dish>_v1 ../results && cd ..
python jobs/sheet.py results/<dish>_v1.jpg 2 720 360 results/<dish>_v1/masters/*.png   # contact sheet for Albert
```
Albert picks the master and the cover (D8). Keep the spec JSON in `jobs/` (PROMPTS.md reads it).

## 3. Clean base (every flavour is edited from it)
```bash
cd jobs && python spec_<dish>.py <dish>_v2.json --clean-only --from <MASTER>     # e.g. --from 01_vanilla_s7
# the job edits from recipe/<tag>_<MASTER>.png, so upload the approved master with the spec:
python launch.py launch <dish>_v2 studio_job.py 600 a100-large <dish>_v2.json ../results/<dish>_v1/masters/<MASTER>.png
python launch.py status JOB    # until COMPLETED
python launch.py fetch <dish>_v2 ../results && cd ..
python tools/photo_check.py base results/<dish>_v2/edits/00_clean_s0.png      # lists any specks with their positions
python tools/retouch.py results/<dish>_v2/edits/00_clean_s0.png results/00_clean_r.png --auto \
    --log assets/<dish>/RETOUCH.json --as 00_clean_r.png                      # or --spot X,Y for each speck
python tools/photo_check.py base results/00_clean_r.png     # must print BASE PASS (E62); look at it at 3-4x too
```

## 4. All flavour photos in one job
```bash
cd jobs && python spec_<dish>.py <dish>_v3.json --from-image 00_clean_r --seeds 0,1,2
python launch.py launch <dish>_v3 studio_job.py 720 a100-large <dish>_v3.json ../results/00_clean_r.png && cd ..
# fetch; contact sheet; crop every garnish at 2x and pick (E60, E61, E63, E66, E67, E68)
python - <<'PY'   # copy picks as JPEG q92
from PIL import Image
Image.open('results/<dish>_v3/edits/02_xxx_s1.png').convert('RGB').save('assets/<dish>/02_xxx.jpg', quality=92, optimize=True)
PY
```
Record every pick in `assets/<dish>/SOURCES.md` (file | job tag | image | notes) (E70). Model load is about 3 minutes
and each edit about 14 seconds, so put every retake and prompt variant into ONE job.

## 5. Content
```bash
cp content/pannacotta.json content/<dish>.json    # then write every card (2_ingredients, 3_quantities, 4_method)
python tools/us_measures.py fill content/<dish>.json         # never type US amounts (E24, E25)
python tools/validate.py content/<dish>.json                 # 0 FAIL; fix every WARN or accept it with a reason
python tools/photo_check.py post content/<dish>.json         # now that the cards name the photos: look at
                                                             # slides/<dish>/speck_candidates.jpg (E62)
python tools/errors.py checklist ingredients quantities method tips copy
```

## 6. Tests and precheck
```bash
python -m pytest -q tests/
python tools/precheck.py content/<dish>.json                 # re-renders slides; writes slides/<dish>/precheck.json
```
Look at every slide (contact sheet) after any render.py change (E88).

## 6a. Caption pack
```bash
cp content/pannacotta_caption.json content/<dish>_caption.json   # write hook, intro, tips, save, question, hashtags,
                                                                  # alt text (from the photos at 2x)
python tools/caption.py check content/<dish>_caption.json       # 0 FAIL, 0 WARN
python tools/precheck.py content/<dish>.json                     # also writes caption.txt, alt_text.txt, POSTING.md
```
The flavour list and allergen line are generated from the cards; never type them (E100, E105).

## 7. Independent review
- Launch a NEW agent (no shared context) with `review/prompts/full_review.md`, filled in.
- While it runs, prepare the delivery files (contact sheets, skill package) - do not wait idle.
- Check the report file exists before reading a verdict (E112).

## 8. Learn, fix, re-review
```bash
python tools/errors.py ingest reviews/<dish>_<date>[_rN].md   # files every tagged finding; lists the NEW ones
# classify each NEW finding in skill/errors.yaml (prevent rule; validate rule + test if a script can see it)
python tools/errors.py md && python tools/errors.py check && python -m pytest -q tests/
```
Fix every BLOCKER and MAJOR; fix MINORs that are cheap; for photos, either retake (one batched job) or change the words
to match a good photo. Re-run step 6, then a new review (`full_review.md` after a FAIL, `confirmation_review.md` after
changes to a passed post). Repeat until PASS.

## 9. Docs, commit, upload, deliver
```bash
python tools/errors.py md && python tools/prompts_doc.py      # generated docs current (tests check this)
# HANDOVER.md status; docs/LEARNINGS.md (faster ways found); skill/SKILL.md if the process changed
git add -A && git commit -m "..." && git push                  # commit lines per CLAUDE.md
python - <<'PY'   # slides to Hugging Face
from huggingface_hub import HfApi
HfApi().upload_folder(folder_path='slides/<dish>', path_in_repo='recipe/posts/<dish>',
                      repo_id='Greattests/qrl-exp0070-job', repo_type='dataset', allow_patterns=['*.png', '*.json', '*.jpg', '*.txt', '*.md'])  # caption files too
PY
python tools/package_skill.py                                 # the skill package for Albert's account copy
```
After any big change to the process (and before a new dish): a cold-start audit with
`review/prompts/handover_audit.md`; fix its gaps; record the resolution at the end of the audit file.

Send Albert: the verdict and round history, the slides contact sheet, the cover and one card, the photo sheet, the
skill package, and the AI-label reminder. Standout first, short lines (he reads on a phone).
