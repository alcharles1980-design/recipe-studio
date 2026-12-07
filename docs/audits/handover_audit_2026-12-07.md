# Handover and error-catalogue audit (7 Dec 2026)

**Verdict: READY WITH GAPS.** A new agent can understand the project, resume panna cotta and run every check from the
repo alone, and every published photo's prompt, seed and base are in the repo. A second dish (tiramisu) is not ready
yet: it runs into a locked house style that does not fit it, panna-cotta-only code, one runbook command that fails as
written, and no food-safety rules for raw egg or alcohol. The catalogue's machinery works and 11 of 13 sampled findings
are filed correctly. But "auto" claims more than the checks do, a few prevent rules are proven weak, and the risks a
second dish brings have no entries yet.

Auditor: a fresh agent with no earlier context, starting from `AGENTS.md` only. The audit was read-only: no project
file was edited, git was not run, no GPU job was launched and no key file was read. The repo snapshot is from about
05:00-05:10 ET. The main session was still writing files then (`CLAUDE.md` and the `.skill` package changed around
05:00-05:01). `photo_check.py post` rewrote `slides/pannacotta/speck_candidates.jpg`, as allowed. The simulations ran
on temp copies under `/tmp`.

## Gaps

| # | Severity | Area | Gap | Suggested fix |
|---|---|---|---|---|
| 1 | HIGH | House style vs a new dish | The house style is locked as "smooth dome in a sauce pool": D4 and D5, `CLAUDE.md`, and `jobs/house_style.py` KEEP ("the same smooth dome shape and size"). `1_recipe_concept.md` 1.2 and `5_imagery.md` 5.1 say each dish picks its own serving form. Tiramisu is layered and has no sauce, so it cannot satisfy both. No answer from Albert is recorded, and `house_style.py` may change only when he asks. | Before any tiramisu spend, ask Albert to choose: a moulded dome, a neat square on the coupe plate, or a glass; and a sauce pool or none. Record the answer as D18. Then make KEEP and `edit_prompt` take the dish's form instead of "dome" and "sauce pool". |
| 2 | HIGH | Generic pipeline | Every tool still carries panna cotta constants. `spec_pannacotta.py` hard-codes the master name `01_vanilla_s7`, a CLEAN prompt about "panna cotta ... amber caramel sauce pool", and the flavour list. `jobs/spec_from_content.py` does not exist. `render.py` prints a fixed "Sauce & garnish" heading (line 211). `validate.py` RULES and its ratio code assume gelatin: gelatin %, bloom water, sugar line named "Sugar...", the "80–85" + "Do not boil" check, and the mould/portion wording. `photo_check.py` BAND is tuned to the sides of a dome. `prompts_doc.py` imports only `spec_pannacotta`. WORKFLOW's only advice for a new dish is "copy and edit". | Build HANDOVER next step 2 (the photo plan in the content file, `spec_from_content.py`, and a list label taken from the content file) before tiramisu. Failing that, add a "new dish readiness" list to WORKFLOW that names each constant and its file. |
| 3 | HIGH | Food safety for new dish types | Raw or lightly cooked egg, alcohol and caffeine have no author rule, no catalogue entry and no `validate.py` check. Only the reviewer brief (D14) mentions raw egg. Classic tiramisu uses raw eggs and Marsala. | Add the new catalogue entries in (g): raw egg and alcohol, each with a validate rule and a test. Add the rules to `2_ingredients.md` and `4_method.md`. |
| 4 | MEDIUM | Runbook (WORKFLOW step 3) | The clean-base launch line uploads no master image. `studio_job.py` then finds neither `masters/<from>.png` nor `recipe/<tag>_<from>.png`, and the job fails after setup. `--only XX` is an undocumented sentinel meaning "no flavours", and it reads like a placeholder. The spec's `from` is hard-coded and has no flag. | Add the master PNG to the launch line. Add `--from NAME` and `--clean-only` flags. Give `launch.py` a dry-run that checks every `from` image is either made in the job or uploaded. |
| 5 | MEDIUM | Order of work | WORKFLOW step 4 runs `photo_check.py post content/<dish>.json` before step 5 creates the content file. SKILL puts the recipe (sections 2-4) before the photos (5); WORKFLOW puts the photos (2-4) before the content (5). SKILL golden rule 2 and 5_imagery 5.3 say "the recipe drives the photo", while E56 says "choose the photo first" and LEARNINGS says "change the words to match a good photo". | Pick one order, and say when a good photo may change the words. Move `photo_check post` after the content step. |
| 6 | MEDIUM | Catalogue: "auto" overstated | E10's automatic part fires only when a card has no "to finish" line and no tip says "top". I simulated r1#1 and r3#5: neither is flagged. E41 is marked `auto` but misses r1#13 ("hot cream" with no heating step; simulated). E89 has no test of its own: its test "step too long" only checks step length. E54's catalogue entry names that same test, but "four method steps" is the one that checks its rule. `errors.py check` only looks for the rule and test text anywhere in the code. 22 of the 34 auto and auto+review rules only WARN, and precheck still PASSes with WARNs. That includes E03 ("no ratio rules"), so a new dish with no ratio checks passes precheck. | Give each test the error id as its pytest id, and make `check` require it. Make E41 `auto+review` and E03 a FAIL. Strengthen E10: every item a tip puts "on top" needs a list line. Make precheck require each WARN to be listed as accepted in the content file. |
| 7 | MEDIUM | Catalogue: classification | r1#20 and r2#11 are filed under E62. Their specks were vanilla seeds carried into edits made straight from the vanilla master (jobs v2 and v3, `from: 01_vanilla_s7`). That is E79, whose `seen` list says only "build". r1#6's second half (salt flakes on top in no list line) lacks E10. r4#2(b) (scratched shard faces where the tip makes a plain snapped shard) is filed as E61; E56 fits better. | Re-tag these four findings, then run `errors.py md` and `check`. |
| 8 | MEDIUM | Catalogue: weak prevent rules | E68's wording was used word for word on the published matcha photo (v7 `07_matcha_s0`), and round 4 (#4) still found a crust running down the sides. E01's "renders well" list includes toasted desiccated coconut, which failed at 2x in r3#4 and r4#5 and was only accepted. E13 ("prep after a comma in the line") conflicts with E17's 24-character names; r1#17 had to move "chopped" into the step. E111's "re-run validate" cannot catch the r3#5 regression. | Rewrite these four rules as shown in (e). |
| 9 | MEDIUM | Stale and contradictory guidance | `5_imagery.md` 5.5 still recommends "loosely curled shavings, as made with a vegetable peeler", "a few wisps of very fine dark-green lime zest" and "no specks". These contradict 5.5a, E01 and E75. README says "no specks", "8 steps" and "card photos 01-10 from set v2". The `1_recipe_concept.md` short-name example is "Wild Blueberry", which E96 says not to use. SKILL §5 says cards 02-N are "edited from the master", against E79. The gelatin range is 1.1-1.4% in SKILL, 1.2-1.4% in CHECKLIST and 1.0-1.45% in `validate.py`. Sugar is 8-11% in SKILL and 4-11.5% in `validate.py`. | Clean up these lines. Add the "superseded advice" entry in (g) with a grep check. |
| 10 | MEDIUM | Photo reproducibility | Retouching has no script and no recorded spots. That covers the clean base `00_clean_r`, the cover crumb, and the specks on 02, 08 and 10. GPU libraries are installed with `pip install -U` (unpinned), yet E120 says `launch.py` "pins the packages". `results/` is git-ignored, so the retouched base exists only on Hugging Face. | Add `tools/retouch.py IN OUT --spot x,y,r ...` and have it write the spots into SOURCES.md. Pin diffusers, transformers, peft and accelerate, and record the versions for each job. Correct E120. |
| 11 | MEDIUM | Gate compliance | `content/pannacotta.json` changed at 04:47:56, after the round-5 PASS at 04:46:58 (raspberries 180 g -> 220 g). No confirmation review followed. The change relies on an exception still "awaiting Albert's OK" (DECISIONS defaults, E110), while AGENTS.md says "no exceptions". | Record Albert's OK in DECISIONS, or run a short round 6. |
| 12 | MEDIUM | Open questions | Reviews asked twice to "ask Albert" whether the rules should say "dome" or "pudding shape" (r1#21, r2#15). They also left photo polish to "accept with Albert": coconut, matcha dust, bean size, shard flecks. No answer is recorded anywhere. | Add an "Open questions for Albert" list to HANDOVER, and add D-rows as he answers. |
| 13 | MEDIUM | Caption stage | Section 8 is not built (E100-E103 are pending), so no post can be delivered complete. HANDOVER puts captions before any new dish. | Build Section 8, or confirm with Albert that tiramisu may come first. |
| 14 | MEDIUM | Key access for other tools | The only documented route to the Hugging Face token is the lab's key handoff. It needs a Supabase connector SQL call, the quant-research-lab tools and AQA's public key. A non-Claude agent or a person has no documented route, and AGENTS.md forbids asking Albert to paste a key. | Document a route for a person: Albert runs `hf auth login` on the machine. Add a fallback that needs no connector. |
| 15 | MEDIUM | Imagery coverage | Imagery accounts for 28 of the 82 tagged occurrences (34%). Its only automatic check is the speck gate. The most frequent error, E61 (9 occurrences), is checked only by eye. | Build the vision-model pre-check from LEARNINGS (estimate the cost first), plus a simple garnish-size measurement on a crop. |
| 16 | LOW | Setup | `requirements.txt` lacks pyyaml, opencv-python-headless, numpy and pytest, so pytest fails in a clean environment. WORKFLOW only says "+ pyyaml, opencv if missing". | Add them. |
| 17 | LOW | CLI | `python jobs/launch.py` with no arguments crashes with a ValueError traceback instead of printing usage. Its usage line also leaves out the extras (spec JSON, images). | Print the docstring when the command is missing or unknown. |
| 18 | LOW | Stale error ids in code | `photo_check.py` and `test_photo_check.py` cite E42 for specks; specks are E62, and E42 is "purée into the hot base". `validate.py` comments cite E05, E06 and E60 for what are now E14, E18 and E95. The yaml says ids are never renumbered. | Fix the comments, and add the id check in (g). |
| 19 | LOW | US measures | Keyword matching converts some names silently and wrongly. "Icing sugar 100 g" gives "½ cup" (granulated sugar's density; about ¾ cup + 1 tbsp is right). Condensed milk, buttermilk (read as butter) and cream of tartar are also mis-read. E32 only covers names with no keyword at all. | Look up whole names, and add tests for these cases. |
| 20 | LOW | PROMPTS.md | It shows today's house KEEP rather than each job's own `keep`; today they are all equal (checked). The clean-base prompt comes only from `spec_pannacotta.py`. | Print each job's `keep`, and read every `spec_*.py`. |
| 21 | LOW | Runbook (WORKFLOW step 2) | The default spec also makes 9 flavour edits from the master. That wastes GPU time and goes against E79; WORKFLOW says this step makes masters and covers only. | Add a `--masters-only` flag. |
| 22 | LOW | Small inconsistencies | SKILL §7's round history stops at round 4. HANDOVER says "57 tests"; there are 51 content tests and 58 in total. `7_review.md` names reports without `_rN`. CLAUDE.md's reading order lists README where AGENTS.md lists 0_errors. The retouched base is at `recipe/pannacotta_v6_...` in `5_imagery.md` but `_v7_` in SOURCES.md (both probably exist). `spec_pannacotta.py` still asks for peeler shavings for 02, which 5.5a says to avoid; the card says snapped shards. | Fix each in one pass. |

---

## Part 1: cold start

### a) What the project is, where it stands, the next step

- **What:** the source of truth for Albert's Instagram account Easy Recipes Made Simple (@easy_recipes_simple). Albert
  names a dish and gets a 12-slide carousel: cover, 10 recipe cards, closing (`AGENTS.md`, `HANDOVER.md` §1).
  - The photos are AI images made on Hugging Face GPU jobs: Z-Image-Turbo makes the master and covers, then
    Qwen-Image-Edit-2511 + Lightning edits the other flavours (`jobs/studio_job.py`, `jobs/house_style.py`).
  - The slides are rendered by `render.py`. Content is checked by `tools/validate.py` and `tools/precheck.py`.
  - Every post also gets an independent review by a fresh agent (D15).
- **Status (`HANDOVER.md` §2, `AGENTS.md` §3):**
  - The first post, "10 Panna Cotta Variations", is done. It went through 5 review rounds (24, 15, 12, 10, then 1
    findings) and ended with PASS; the one MINOR from round 5 was fixed word for word.
  - Slides are in `slides/pannacotta/` and photos in `assets/pannacotta/`.
  - The error catalogue has 87 entries and every one of the 62 review findings is classified.
  - The handover docs (D17) are done.
  - Not recorded anywhere: whether Albert has posted it. Still open: Albert's OK on the no-confirmation-round exception
    (gap 11).
- **Next step (`HANDOVER.md` §3):**
  1. Caption, hashtags, alt text and allergen line for panna cotta (Section 8; E100-E103; `docs/CHECKLIST.md` §5-6).
  2. A generic dish pipeline (`jobs/spec_from_content.py`).
  3. The next dish (tiramisu is listed under "later").

### b) "Do tiramisu next": the exact sequence, with every stuck point

Sources: `docs/WORKFLOW.md` steps 0-9 and `skill/SKILL.md` sections 0-9. **[STUCK n]** marks a point where I would be
stuck, unsure, or would have to ask.

**0. Set up**
```bash
git clone https://github.com/alcharles1980-design/recipe-studio && cd recipe-studio
pip install --break-system-packages -r requirements.txt   # [STUCK 1] also needs pyyaml, opencv-python-headless, numpy, pytest
# Hugging Face token: lab key handoff (HANDOVER §4) - [STUCK 2] needs the Supabase connector + quant-research-lab; no route for a non-Claude tool or a person
python -m pytest -q tests/
```

**1. Pre-flight and plan (SKILL §1, WORKFLOW 1)**
```bash
python tools/errors.py checklist            # read once
python tools/errors.py checklist concept
```
- Message Albert (1_recipe_concept 1.1): which tiramisu (classic raw egg, cooked zabaglione, or eggless), alcohol or
  not, 10 flavours.
- **[STUCK 3, HIGH] Serving form and house style.**
  - D4, D5, CLAUDE.md and `house_style.KEEP` fix "smooth dome ... in a pool of sauce".
  - Tiramisu is layered and has no sauce.
  - 5_imagery 5.1 says each dish defines its own form, but `house_style.py` may change only when Albert asks.
  - So I must ask him (dome / square on the plate / glass; sauce pool or none) before any spend.
- **[STUCK 4] No sauce in classic tiramisu.**
  - The content schema has a `sauce` list.
  - `render.py` prints "Sauce & garnish" (hard-coded).
  - `edit_prompt` always says "The sauce pool becomes ...".
  - This needs a decision and a code change.
- Write `dishes/tiramisu.md`, using `dishes/pannacotta.md` as the model. It needs the base with sources (mascarpone,
  eggs or yolks, sugar, savoiardi, coffee, Marsala, cocoa), a method skeleton and a 10-row flavour table.
- **[STUCK 5, HIGH] Raw egg safety.**
  - There is no rule in references 2-4 and no catalogue entry or validate check; only reviewer brief D14 mentions it.
  - I would have to decide, or ask, between pasteurised eggs and yolks cooked to 71 °C (160 °F).
  - Alcohol and caffeine are only flagged in the caption (2_ingredients 2.6), and the caption stage is not built.
- **[STUCK 6, HIGH] Ratio rules.**
  - WORKFLOW step 1 says "Add the dish's ratio ranges to RULES" (E03).
  - But the RULES schema and code only know gelatin %, bloom water, "Sugar..." and portion.
  - Tiramisu ratios (mascarpone : egg : sugar, coffee soak per biscuit, biscuits per serving) need new code and tests.
  - E03 is only a WARN, so without this precheck still passes.
- Garnish: the cocoa dusting is tiramisu's signature top. 5.5a lists "heavy dustings" under avoid, and E68's prevent
  wording is proven weak, so the dusting needs a 3-seed test first (E01).
- Send Albert the flavour list and the serving-form question; wait.

**2. Master and cover photos (WORKFLOW 2)**
```bash
cp jobs/spec_pannacotta.py jobs/spec_tiramisu.py   # [STUCK 7] no generic builder (spec_from_content.py "to build");
#   rewrite VANILLA/V_SAUCE/V_GARNISH/FLAVOURS/CLEAN by hand; KEEP still says "smooth dome" (STUCK 3)
cd jobs
python spec_tiramisu.py tiramisu_v1.json            # [note] the default spec also makes 9 edits from the master (gap 21)
python launch.py launch tiramisu_v1 studio_job.py 900 a100-large tiramisu_v1.json   # worst case $0.63
python launch.py status JOB                          # poll until COMPLETED (E121)
python launch.py fetch tiramisu_v1 ../results && cd ..
python jobs/sheet.py results/tiramisu_v1.jpg 2 720 360 results/tiramisu_v1/masters/*.png
```
Albert picks the master and the cover. That is a human gate.

**3. Clean base (WORKFLOW 3)**
```bash
# edit spec_tiramisu.py so edits.from = Albert's master (no flag for it)  [STUCK 8]
cd jobs && python spec_tiramisu.py tiramisu_v2.json --chain-clean --only XX --seeds 0   # [STUCK 9] "XX" = sentinel for "no flavours", undocumented
python launch.py launch tiramisu_v2 studio_job.py 600 a100-large tiramisu_v2.json \
    ../results/tiramisu_v1/masters/01_<x>_s<N>.png && cd ..   # [STUCK 10] WORKFLOW omits this image; as written the job fails
# retouch specks -> results/00_clean_r.png   [STUCK 11] no retouch script or parameters; the file name has no dish (it overwrites panna cotta's local copy)
python tools/photo_check.py base results/00_clean_r.png   # BAND is tuned to a dome's sides; unsure it covers a tiramisu slice
```
**[STUCK 12]** The clean base exists to remove vanilla seed specks, and its CLEAN prompt is about panna cotta. Nothing
says when a dish can skip it or how to word it.

**4. All flavour photos (WORKFLOW 4)**
```bash
cd jobs && python spec_tiramisu.py tiramisu_v3.json --from-image 00_clean_r --seeds 0,1,2
python launch.py launch tiramisu_v3 studio_job.py 720 a100-large tiramisu_v3.json ../results/00_clean_r.png && cd ..
# crop each garnish at 2x; copy picks to assets/tiramisu/NN_x.jpg (JPEG q92); write assets/tiramisu/SOURCES.md
python tools/photo_check.py post content/tiramisu.json    # [STUCK 13] the content file does not exist until step 5
python tools/errors.py checklist imagery prompts
```

**5. Content (WORKFLOW 5, SKILL §2-4, §6)**
```bash
cp content/pannacotta.json content/tiramisu.json    # rewrite every field; cover meta time e.g. "30 min / + 6 h to chill"
# add DENSITY rows with sources for mascarpone, cocoa powder, Marsala/liqueur, savoiardi (or use counts)  [STUCK 14]
#   - us_measures raises KeyError for them (good); watch the icing-sugar keyword trap (gap 19)
python tools/us_measures.py fill content/tiramisu.json
python tools/validate.py content/tiramisu.json      # expect WARN "no ratio rules", and "method never says 6" if the method says "dish"/"squares"
python tools/errors.py checklist ingredients quantities method tips copy
```

**6. Tests and precheck**
```bash
python -m pytest -q tests/
python tools/precheck.py content/tiramisu.json      # PASS even with every WARN (gap 6)
```

**7-8. Independent review, learn, fix, re-review**
- Fill in `review/prompts/full_review.md` (tiramisu, round 1, date) and give it, with `review/INDEPENDENT_REVIEW.md`,
  to a fresh agent. The report goes to `reviews/tiramisu_<date>.md`; check it exists (E112).
```bash
python tools/errors.py ingest reviews/tiramisu_<date>.md
# classify NEW findings in skill/errors.yaml (pytest fails until every finding is classified - by design)
python tools/errors.py md && python tools/errors.py check && python -m pytest -q tests/
```
- Retake photos in one batched job, re-run step 6 and review again until PASS.
- The reviewer brief's section D is written around gelatin; raw egg appears only as one line in D14.

**9. Docs, commit, upload, deliver**
```bash
python tools/errors.py md && python tools/prompts_doc.py   # [STUCK 15] prompts_doc only imports spec_pannacotta (tiramisu's CLEAN prompt is not shown)
git add -A && git commit && git push                       # commit lines per CLAUDE.md
# HF upload of slides/tiramisu (WORKFLOW 9 snippet); skill package zip (no build script)
```
**[STUCK 16]** There is no caption, hashtags, alt text or allergen line (Section 8 is not built), so the delivery is
incomplete. HANDOVER's order puts this, and the generic pipeline, before any new dish; I would confirm with Albert.

### c) The cheap read-only commands

| Command | Result | As documented? |
|---|---|---|
| `python -m pytest -q tests/` | 58 passed in 5.6 s | Yes. HANDOVER says "57 tests" for the content checker; there are 51 content tests, 3 photo tests and 4 catalogue tests. |
| `python tools/errors.py checklist concept` | E01-E04, exit 0 | Yes |
| `python tools/errors.py review` | 29 items to check by eye (review + auto+review), exit 0 | Yes |
| `python tools/errors.py metrics` | 5 rounds: 24 / 15 / 12 / 10 / 1 | Yes, the same as `0_errors.md` |
| `python tools/errors.py check` | "87 errors, 62 review findings classified", exit 0 | Yes |
| `python tools/prompts_doc.py --check` | "PROMPTS.md up to date", exit 0 | Yes |
| `python tools/validate.py content/pannacotta.json` | 0 FAIL, 1 WARN (card 02 gelatin 0.91%, covered by its set_note), exit 0 | Yes |
| `python tools/photo_check.py post content/pannacotta.json` | Card 01 skipped (vanilla); 3 candidates on 04, 1 on 10; crop sheet written; exit 0 | Yes. I looked at the sheet: edges and glare, not specks. |
| `python jobs/launch.py` (no args) | `ValueError: not enough values to unpack`, exit 1 | **No usage message**, unlike `errors.py` and `photo_check.py` |
| Extra: `photo_check.py base` on temp copies | Raw `00_clean_s0`: BASE FAIL with 4 spots, including the 3 known ones at (766,413), (1099,447), (770,548). Retouched `00_clean_r`: BASE PASS | The gate works on the real images |

### d) Are all prompts in the repo?

I checked five published photos programmatically against `jobs/<tag>.json`. All five match exactly.

| Photo | Job, image | Seed in PROMPTS.md and the JSON | Base | Prompt text equal |
|---|---|---|---|---|
| 04_espresso.jpg | pannacotta_v7, edits/04_espresso_s1 | 1 = 1 | 00_clean_r = 00_clean_r | yes |
| 08_raspberry.jpg | pannacotta_v4, edits/08_raspberry_s0 | 0 = 0 | 00_clean_s0 = 00_clean_s0 | yes |
| 09_passionfruit.jpg | pannacotta_v3, edits/09_passionfruit_s0 | 0 = 0 | 01_vanilla_s7 = 01_vanilla_s7 | yes |
| cover.jpg (extra) | pannacotta_cover_v3, covers/cover_s23 | 23 = 23, 1440 x 1152 | n/a | yes |
| 05_coconut.jpg (extra) | pannacotta_v7, edits/05_coconut_a_s1 | 1 = 1 | 00_clean_r | yes |

Caveats. The prompts are all in the repo, but four of the eleven published photos cannot be re-made from the repo
alone, and four more depend on a hand-retouched file:
- For edits, the prompt sent to the model is the item's prompt plus KEEP. PROMPTS.md prints KEEP once, in §1. Every
  job's `keep` equals today's `house_style.KEEP` (checked), so this is right today, but it would mislead if KEEP
  changes (gap 20).
- Where each base lives:
  - `01_vanilla_s7` is in HF `outputs_pannacotta_v2_A`.
  - `00_clean_s0` was made inside job v4.
  - `00_clean_r` was retouched by hand, with no recorded steps, and exists only on HF (`results/` is git-ignored).
- The finished photos 02, 08, 10 and the cover were inpainted afterwards; their spots are not recorded.
- Library versions are unpinned (gap 10).
- I did not check that the Hugging Face files exist; that needs the token, which the rules keep me from reading.
- `jobs/spec_pannacotta.py` FLAVOURS no longer match the published 10_blueberry prompt (it was renamed from wild
  blueberry), and its 02 wording asks for peeler shavings, which 5.5a says to avoid. A retake from the spec would use
  different words.

---

## Part 2: the error catalogue

### e) 13 findings drawn at random (seed 20261207) plus 3 targeted checks

| Finding | Filed under | Classification right? | Would the prevent rule have stopped it? |
|---|---|---|---|
| r1#5 coconut rings, zest like chives | E01, E61 | Yes | Partly. E01's "renders well" list sends you to toasted desiccated coconut, which then read as rice or noodles in r3#4 and r4#5 and was only accepted. |
| r1#4 plaque in no list line, cigarette tubes | E01, E10, E56 | Yes | Yes, together. But 5_imagery 5.5 still recommends the peeler-shaving wording (gap 9). |
| r1#23 heaped pistachios | E65 | Yes | Yes |
| r2#3 sauce chocolate not "chopped" | E13 | Yes | Weak. "After a comma in its line" conflicts with E17's 24-character names; r1#17 had to put "chopped" in the step. Rewrite: "in the list line, or in the step that uses it when the line would pass 24 characters". |
| r2#15 brief says 3 beans and "dome moulds" | E51, E113 | Yes | E113 would stop the drift. The real issue, D5 "dome" against a flat-topped photo, was sent to Albert and never answered (gap 12). |
| r2#11 specks on 08 / 10 / 03 | E62 | **No.** The r2 photos were v3 edits made straight from the vanilla master, so this is E79 (+E62). | E62's base gate would also have caught it; the misfile understates E79. |
| r3#6 matcha crust, thick white chocolate | E61, E68 | Yes | **No for E68.** Its prevent wording was used word for word for the published v7 photo and r4#4 still found the crust. Rewrite: "Avoid dusting garnishes (5.5a). If the dish needs one, test 3 seeds and accept with Albert at phone size." |
| r3#5 matcha dust dropped from the list again | E10, E111 | Yes | **No.** E111 says "re-run validate", but validate does not flag this (simulated). Needs an E10 check: every item a tip puts "on top" has a list line. |
| r3#11 vanilla bean vs pod | E12 | Yes | Yes; an automatic rule and test catch exactly this case |
| r4#2 (a) dome specks, (b) scratched shard faces | E61, E62 | (a) yes. (b) better as E56 (the tip makes a plain snapped shard). | (a) Yes: the gate now catches the real specks. (b) No. |
| r4#1 shards "to finish" with no count | E30 | Yes | Yes. It could also be automated (a countable "to finish" line needs "N on each" in a tip). |
| r4#10 tagline repeats "coconut" | E95 | Yes | Yes (the automatic check covers the repeated word) |
| r5#1 180 g raspberries too little | E19 | Yes | Yes; the FRUIT_YIELD rule and its test reproduce it |
| (targeted) r1#20 specks | E62 | **No:** E79, the same cause as r2#11 | as above |
| (targeted) r1#6 caramel shard and salt flakes | E46 | Partly. The unlisted salt on top is E10, and that tag is missing. | E46 yes |
| (targeted) r1#13 hot cream with no heating step | E41 | Yes | The rule is marked `auto`, but `validate.py` misses this wording (simulated); it should be `auto+review` |

**Result:** 11 of 13 random findings are filed correctly. One is wrong (r2#11, which should be E79) and one is partly
wrong (r4#2b). Four prevent rules are weak or contradicted: E01 (coconut), E13 (against E17), E68 (proven
ineffective) and E111 (relies on a check that does not exist). E79's `seen` should hold r1#20 and r2#11.

### f) Five entries marked check: auto, read against the code and tests

| Entry | Rule in validate.py | Named test | Does it really catch the error? |
|---|---|---|---|
| E19 too little fruit for the sieve | `FRUIT_YIELD` and "g sieved purée" (WARN) | "too little fruit for the purée" makes exactly r5#1 | **Yes.** Limits: it is a WARN, works only for berries, mango, cherry and peach, and needs the "Blend N g" wording. |
| E12 two names on one card | `SYNONYMS` and "two names for one ingredient" (WARN) | "vanilla pod vs bean" makes exactly r3#11 | **Yes, for listed pairs.** "Shavings vs curls" (r2#8) is not a pair, so `auto+review` is fair. |
| E10 something on top in no list line | "no garnish: no" (WARN) | "no garnish at all" | **Only the degenerate case:** a card with no "to finish" line and no tip containing "top". Simulated r1#1 (cocoa missing from card 04's line) and r3#5 (matcha dust unlisted): no flag. 0 of the 2 recorded instances I tested were caught. |
| E89 title, short name or tagline too long | "chars (aim <=" | "step too long" | **The code works but nothing tests it.** The rule text also appears in the step-length message, and the named test checks step length. Simulated: a 24-character short name and a 63-character tagline WARN, a 3-line title FAILs. If those lines broke, no test would fail. |
| E54 not exactly 5 steps | "must be 5" (FAIL) | "step too long" | **Caught, but the catalogue names the wrong test.** The test "four method steps" is the one that checks it. |
| (also) E41 heating cue | "heating cue" (WARN) | "cold liquid into caramel" | Catches the caramel cases (r2#4, r3#3), misses r1#13. Should be `auto+review`. |
| (also) E03 no ratio rules | "no ratio rules for" (**WARN**) | "no ratio rules for the dish" (sets dish = "Tiramisu") | Caught as a WARN only, so precheck PASSes a tiramisu post with no ratio checks at all. |
| (also) E62 specks (tool) | BASE FAIL in `photo_check.py` | synthetic image test | **Yes, on real data:** the raw clean base FAILs at the known spots and the retouched base PASSes. |

**Root cause:** `errors.py check` only confirms that the rule text appears somewhere in `tools/*.py` and the test text
somewhere in `tests/*.py`. It cannot tell whether the named test exercises the named rule. In addition, 22 of the 34
auto and auto+review rules are WARNs, which precheck does not block. So "37 caught by a script" means "37 reported by a script", and a
few of those are not even reported.

### g) What is missing, and the stages with thin coverage

**Coverage by stage** (entries, tagged occurrences, automatic checks):

| Stage | Entries | Occurrences | Automatic | Note |
|---|---|---|---|---|
| concept | 4 | 5 | 2 | Thin for a second dish, where concept mistakes cost the most |
| imagery | 11 | 28 | 1 (specks) | 34% of all occurrences; E61 alone has 9 |
| prompts | 6 | 1 | 0 | All working rules |
| quantities | 13 | 6 | 11 | Automation is heaviest where errors are rarest |
| review | 4 | - | 0 | All working rules |
| process | 8 | - | 0 | All working rules |
| caption | 4 | - | - | All pending |

**Suggested new entries** (take the next free ids; fix the stale ids in code comments first, gap 18):

| Title | Stage | Prevent rule | Check |
|---|---|---|---|
| A new dish does not fit the locked house style | concept | In Section 1, compare the dish's serving form with D4, D5 and `house_style.KEEP`. If it is not a turned-out dome in a sauce pool, put 2-3 options to Albert in the one Section 1 message, before any spend. Record his answer as a D-row. | process |
| Shared code still assumes the first dish | concept | Before Section 5, go through the new-dish readiness list and make each item dish-aware: KEEP and the CLEAN prompt, the spec builder, the "Sauce & garnish" label, RULES and method rules, `photo_check` BAND, `prompts_doc`. | process; later auto (a minimal second-dish fixture must validate and render) |
| Raw or lightly cooked egg with no safe method or warning | method | Use pasteurised eggs, or whisk the yolks with the sugar over simmering water to 71 °C (160 °F). Say which on card 01, and warn in the caption (pregnancy, young children, elderly). | auto: an egg in a list line needs "pasteuri" or "71 °C" in a step or tip, else FAIL |
| Alcohol or caffeine not flagged | method / caption | Name the drink in its list line. Give a swap in a tip ("or more coffee"). Flag alcohol and coffee in the caption. | auto: Marsala, rum, brandy, liqueur or wine in a list needs a swap tip |
| The density table matches a keyword inside another ingredient's name | quantities | Look up whole names. Add every new ingredient explicitly, with a source. | auto: test that icing sugar, brown sugar, condensed milk, buttermilk and cream of tartar either raise or convert correctly |
| A photo retouched by hand with no recorded steps | imagery | Retouch only with `tools/retouch.py`, which writes the spots into SOURCES.md. Upload the retouched file beside the job outputs. | tool |
| Same spec, different image | process | Pin the GPU libraries in `launch.py`. Record the installed versions for each job in SOURCES.md. | process |
| A runbook command not run as written | process | Run each WORKFLOW block word for word on the next dish and fix it in the same commit. `launch.py --dry-run` checks that every `from` image is made in the job or uploaded. | tool |
| A lesson reversed but the old advice left in place | review | When a lesson replaces another, delete or rewrite the old line in the same commit. Each entry may list its superseded phrases, and `errors.py check` greps `skill/`, `docs/` and README for them. | auto |
| A question for Albert, or an accepted item, with no recorded answer | review | Every "ask Albert" or "accept with Albert" in a review goes into HANDOVER's open questions and the next message to him, and becomes a D-row when he answers. | process (auto: grep the reviews for "Albert") |
| A WARN accepted by default | review | Precheck fails unless each WARN is listed under `accepted_warnings` in the content file, with a reason. | auto |
| An error id cited in code differs from the catalogue | process | Cite ids from the yaml only. `errors.py check` scans `tools/` and `tests/` for E-numbers and their titles. | auto |
| A test named in the catalogue does not exercise its rule | process | Give each test the error id as its pytest id, and have `check` require it. | auto |
| Caption flavour list differs from the slides (when Section 8 is built) | caption | Build the list from `recipes[].short`. | auto |

---

## What already works well

- `AGENTS.md` gives a clear reading order, hard rules and the loop. HANDOVER, DECISIONS and ALBERT_REQUESTS make the
  intent and every choice easy to follow.
- Every command I was asked to run works, except `launch.py` with no arguments.
- The two generated documents (`0_errors.md`, `PROMPTS.md`) are tested to stay current.
- The ingest-and-check loop guarantees every review finding is filed somewhere.
- PROMPTS.md is complete and exact for every published photo.
- The speck gate catches the real specks on the real base.

---

## Resolution (main session, 7 Dec 2026, after the audit)

| Gap | Status | What was done |
|---|---|---|
| 1 House style vs a new dish | OPEN - needs Albert | HANDOVER "Open questions" 1; WORKFLOW says to answer it before a second dish |
| 2 Generic pipeline | PARTLY | Spec modes `--masters-only`, `--clean-only --from`, `--from-image`; `sauce_label` in render; WORKFLOW "second dish" note. `spec_from_content.py` stays in HANDOVER next steps |
| 3 Raw egg / alcohol / caffeine | FIXED | E58 (FAIL) and E59 (WARN) with validate rules and tests; rules in 2_ingredients 2.5 and 4_method 4.3; caffeine and alcohol in E100 |
| 4 WORKFLOW step 3 | FIXED | Master PNG uploaded in the launch line; `--clean-only --from`; retouch step with `tools/retouch.py` |
| 5 Order of work | FIXED | WORKFLOW states one order; `photo_check post` moved after the content step |
| 6 "auto" overstated | FIXED | Test cases keyed by error id; `errors.py check` requires a tagged case for every auto entry and an auto entry for every tagged case; E41 now auto+review; E03 is a FAIL; precheck fails unaccepted warnings (E93) |
| 7 Misfiled findings | FIXED | r1#20, r2#11 -> E79; r1#6 -> E10; r4#2 -> E56 (added) |
| 8 Weak prevent rules | FIXED | E68, E01, E13, E111 rewritten |
| 9 Stale advice | FIXED | 5_imagery, README, 1_recipe_concept, 3_quantities, SKILL, CHECKLIST, dish brief; E114 + tools/superseded.py + test keep it out |
| 10 Photo reproducibility | FIXED | tools/retouch.py (reproduces the clean base exactly), assets/pannacotta/RETOUCH.json with every spot; diffusers pinned to 0.43.0, versions logged, jobs/GPU_VERSIONS.md |
| 11 Gate compliance | FIXED | Confirmation round 6 run after the raspberry change; the exception is an open question for Albert (4) |
| 12 Open questions | FIXED | HANDOVER "Open questions for Albert"; E115 |
| 13 Caption stage | OPEN - needs Albert | Open question 5 (caption first or next dish) |
| 14 Key access for other tools | FIXED | HANDOVER: `hf auth login` / HF_TOKEN for any tool or person |
| 15 Imagery coverage | OPEN (idea) | Vision-model pre-check in LEARNINGS "ideas", to be costed first |
| 16 requirements.txt | FIXED | pyyaml, opencv-python-headless, numpy, pytest added |
| 17 launch.py usage | FIXED | Prints usage (with the extras) when the command is missing or unknown |
| 18 Stale ids in code | FIXED | E62, E14, E18, E95 in comments |
| 19 US measures | FIXED | Whole-name densities (icing sugar, buttermilk, condensed and evaporated milk, cream of tartar, cream cheese, mascarpone, cocoa, flours, honey, eggs) ahead of the general ones |
| 20 PROMPTS.md | FIXED | Each job's KEEP shown; every jobs/spec_*.py read |
| 21 WORKFLOW step 2 | FIXED | `--masters-only` |
| 22 Small inconsistencies | FIXED | Round history, test count, report naming, CLAUDE.md reading order, both HF paths of the retouched base |
New while fixing: E128 (a tool rewrote the content file's format during a review; fill now writes only on a real change).
