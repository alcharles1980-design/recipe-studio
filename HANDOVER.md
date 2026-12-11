# Handover: start here

This repo is the working memory of the project. Any agent starts at `AGENTS.md` (read order, hard rules, the loop),
then this file, `DECISIONS.md`, `skill/SKILL.md` and `skill/references/0_errors.md`, and carries on without asking
Albert to repeat anything.

## 0. Now (pick up here; rewrite this block at every stage gate and before you stop)

- **Updated:** 10 Dec 2026, ~23:30 ET, after the cheesecake post was delivered (r3 PASS).
- **Current post:** none in flight. Thirteen posts delivered (panna cotta to cheesecake); `python tools/session.py start` confirms.
- **Next action:** ask Albert for the next dish, then skill Section 1.
- **Waiting on Albert:** post links for delivered posts; the cheesecake r3 minors (backlog) only if he wants them fixed.
- **Jobs in flight:** none (`jobs/JOBS.tsv`).
- **Last message to Albert:** the cheesecake delivery (slides, caption, alt text, posting steps, skill package).
- **Photo GPU:** use h200 when the A100 queue waits more than a few minutes (37 images in 4 min = $0.31). Jobs now
  upgrade brotli (10 Dec download bug).
- **Model and effort (recommended, 8 Dec):** Sonnet 5.5 Medium to build a post in a known serving form; Sonnet 5.5 High
  or Opus 5.5 Medium for a new serving form; the independent reviewer on Opus 5.5 High. One post per chat.

## 1. What this is

**Easy Recipes Made Simple** (Instagram **@easy_recipes_simple**) is Albert's new recipe account. Each post is a
carousel of recipe cards for one dish in many variations ("10 Panna Cotta Variations"). The goal is a skill where Albert
says a dish and gets everything needed to post: photos, slides, recipes, caption, hashtags, alt text.

Albert works from an Android phone, often by voice. Keep messages short, show contact sheets, put the standout first.

## 2. Status (8 Dec 2026)

| Part | State | Where |
|---|---|---|
| Photo house style | **Done, locked** | `jobs/house_style.py`, `DECISIONS.md` |
| Photo pipeline (HF GPU jobs) | **Done** for one dish | `jobs/studio_job.py`, `jobs/launch.py`, `jobs/spec_pannacotta.py` |
| Slide templates (cover, card, closing) | **Done, theme A chosen** | `render.py` |
| Recipe content | Panna cotta written and reviewed: 0 FAIL, 1 accepted WARN (card 02 gelatin, set_note) | `content/pannacotta.json`, `dishes/pannacotta.md` |
| First post (pannacotta) | **DONE 7 Dec 2026: independent review PASS; delivered; on Hugging Face `recipe/posts/pannacotta/`.** (rounds 24 -> 15 -> 12 -> 10 -> 1 -> 0 findings; round 6 confirmed the round-5 fix, 0 findings). Accepted photo polish: coconut texture at 2-4x, matcha dust texture, bean size about a quarter of the top, card 01 shard flecks | `slides/pannacotta/`, `reviews/`, HF `recipe/posts/pannacotta/` |
| Caption, hashtags, alt text | **Done** (see caption pack below) | `tools/caption.py`, `skill/references/8_caption.md` |
| **Post 2: egg-free mousse, 10 flavours** | **DONE 7 Dec 2026: review r3 PASS, confirmation r4 PASS (0/0/4, all doc drift, fixed); delivered to Albert; on Hugging Face `recipe/posts/mousse/`.** Rounds 24 -> 11 -> 5 -> 4 findings. Open: Albert's call on the card 04 crumb look (2a question 6). Photos 9 GPU jobs, about $1.80, none above $0.63 | `content/mousse.json`, `content/mousse_caption.json`, `slides/mousse/`, `assets/mousse/`, `dishes/mousse.md`, `jobs/spec_mousse.py`, `reviews/mousse_2026-12-07*.md` |
| **Post 3: 10 spaghetti sauces** | **DONE 8 Dec 2026: r2 PASS, confirmation r3 and r4 PASS (0/0/5); delivered to Albert; on Hugging Face `recipe/posts/spaghetti/`.** r1 34 -> r2 15 -> r3 6 -> r4 5 findings; r4's card minors in the backlog; photo looks that pass at phone size but not at 2x are with Albert (2a question 7). Photos 7 GPU jobs, about $1.40, none above $0.63 | `content/spaghetti.json`, `content/spaghetti_caption.json`, `slides/spaghetti/`, `assets/spaghetti/`, `dishes/spaghetti.md`, `jobs/spec_spaghetti.py`, `reviews/spaghetti_*` |
| **Post 4: 12 omelettes** | **DONE 8 Dec 2026: r1 FAIL (1/2/27), r2 PASS (0/0/10); delivered to Albert; on Hugging Face `recipe/posts/omelette/`.** D27-D32. Photos: card 01 + cover (B7, kept as retouched, D32) from Z-Image masters; cards 02-12 one Z-Image master each on seed 51 (edit route rejected, E159); 7 GPU jobs, about $1.90, none above $0.63. r2 minors in the backlog (section 3) | `content/omelette.json` (from `jobs/build_omelette_content.py`), `content/omelette_caption.json`, `slides/omelette/`, `assets/omelette/`, `dishes/omelette.md`, `jobs/spec_omelette.py`, `reviews/omelette_*` |
| **Post 5: 12 biryanis** | **DONE 8 Dec 2026: r1 FAIL (0/4/25), r2 PASS (0/0/12); delivered to Albert; on Hugging Face `recipe/posts/biryani/`.** D33-D39 (Keema -> Kofta D37, cover S51 D38, saffron optional D39). Photos: one Z-Image master per flavour (biryani_v1, seed 51; Kolkata s7), keema retake failed (E164), kofta job; 3 GPU jobs about $0.80, none above $0.63. r2 minors in the backlog (section 3) | `content/biryani.json` (from `jobs/build_biryani_content.py`), `content/biryani_caption.json`, `slides/biryani/`, `assets/biryani/`, `dishes/biryani.md`, `jobs/spec_biryani.py`, `reviews/biryani_*` |
| **Post 6: 12 Thai curries** | **DONE 8 Dec 2026: r1 FAIL (0/12/16), r2 FAIL (0/1/16), r3 FAIL (0/1/5), r4 PASS (0/0/3); delivered to Albert; on Hugging Face `recipe/posts/thaicurry/`.** D40-D42. Photos: one Z-Image master per curry (thaicurry_v1, seed 23), khao soi redrawn without rice, panang retake (basil); prawn retake still head-on, so card 08 lists whole prawns. Cover S7 provisional (2a question 9). 3 GPU jobs (one cancelled while queued), under $2 worst case, none above $0.83. r4 minors in the backlog (section 3) | `content/thaicurry.json` (from `jobs/build_thaicurry_content.py`), `content/thaicurry_caption.json`, `slides/thaicurry/`, `assets/thaicurry/`, `dishes/thaicurry.md`, `jobs/spec_thaicurry*.py`, `reviews/thaicurry_*` |
| **Post 7: 15 cookies** | **DONE 8 Dec 2026: r1 PASS (0/0/18, cheap minors fixed), r2 PASS (0/0/9), r2 minors fixed, r3 PASS (0/0/3); delivered to Albert; on Hugging Face `recipe/posts/cookies/`.** r2 minors in the backlog (section 3). D44-D47: stack of 3 on the gold-rim plate, the 15, one chewy base dough, makes 16; cover C88. Photos: cookies_v1 (one Z-Image job, 15 x 3 seeds + 4 covers, seed 23 picks, speculoos s7), under $0.83. Renderer: 13-15 cards close on a 5 x 3 grid | `content/cookies.json` (from `jobs/build_cookies_content.py`), `content/cookies_caption.json`, `slides/cookies/`, `assets/cookies/`, `dishes/cookies.md`, `jobs/spec_cookies.py` |
| **Post 8: 15 salad dressings** | **DONE 8 Dec 2026: r1 FAIL (0/6/17), r2 FAIL (1/1/8: frozen produce eaten uncooked, E188), r3 PASS (0/0/3, fixed), confirmation r4 PASS (0/0/2); delivered to Albert; on Hugging Face `recipe/posts/dressings/`.** D48-D52: a small salad + glass jug on the gold-rim plate, the 15, makes 250 ml, Caesar on mayonnaise; cover R23, raspberry (D53). Photos: dressings_v1 (seed 23) + dressings_covers, under $1.25 in all | `content/dressings.json` (from `jobs/build_dressings_content.py`), `content/dressings_caption.json`, `slides/dressings/`, `assets/dressings/`, `dishes/dressings.md`, `jobs/spec_dressings*.py` |
| **Post 9: 15 burger creations** | **DONE 8 Dec 2026: r1 FAIL (3/2/22), r2 FAIL (0/1/15), r3 PASS (0/0/10); delivered to Albert; on Hugging Face `recipe/posts/burgers/`.** D54-D57: open burger on the gold-rim plate, makes 4, patties cooked through (FSA); cards 01 / 12 / 14 renamed to match photos (Classic Cheeseburger, Surf & Turf, Beef & Halloumi); 11 Mushroom & Swiss (D58, salmon drew raw 3 times); cover K7. r1 FAIL (3/2/22). Photos: burgers_v1 + burgers_retake1, under $1.25 | `content/burgers.json` (from `jobs/build_burgers_content.py`), `content/burgers_caption.json`, `slides/burgers/`, `assets/burgers/`, `dishes/burgers.md`, `jobs/spec_burgers*.py` |
| **Post 10: 11 fried rice dishes** | **DONE 8 Dec 2026: r1 FAIL (0/4/14), r2 FAIL (0/1/9), r3 PASS (0/0/7); delivered to Albert; on Hugging Face `recipe/posts/friedrice/`.** D59-D64: smooth dome on the gold-rim plate, serves 2, 400 g cold cooked rice to steaming hot (FSA), photos friedrice_v1 seed 23 approved, nasi goreng British Lion egg with a runny yolk, cover P23. Photos: friedrice_v1 + retake1, under $1.30 | `content/friedrice.json` (from `jobs/build_friedrice_content.py`), `content/friedrice_caption.json`, `slides/friedrice/`, `assets/friedrice/`, `dishes/friedrice.md`, `jobs/spec_friedrice*.py` |
| **Post 11: 11 couscous recipes** | **DONE 10 Dec 2026: r1 FAIL (0/6/17), r2 FAIL (0/2/9), r3 PASS (0/0/4); delivered to Albert; on Hugging Face `recipe/posts/couscous/`.** D65-D70: loose mound on the gold-rim plate, serves 4, giant couscous simmered 250 g in 500 ml stock (D69), card 06 diced lamb (D70), cover R7. Photos: couscous_v1h (H200) + retake2c, about $0.75 | `content/couscous.json` (from `jobs/build_couscous_content.py`), `content/couscous_caption.json`, `slides/couscous/`, `assets/couscous/`, `dishes/couscous.md`, `jobs/spec_couscous*.py` |
| **Post 12: 11 fried chicken recipes with dips** | **DONE 10 Dec 2026: r1 FAIL (0/7/11), r2 PASS (0/0/13); delivered to Albert; on Hugging Face `recipe/posts/friedchicken/`.** D71-D76: pile + dip bowl on the gold-rim plate, serves 4, bone-in on 7 cards (D76; the photos show bones), boneless on 06/08/09, wings on 04, cover K23. Photos: friedchicken_v1, _b, _n (H200), about $0.90 | `content/friedchicken.json` (from `jobs/build_friedchicken_content.py`), `content/friedchicken_caption.json`, `slides/friedchicken/`, `assets/friedchicken/`, `dishes/friedchicken.md`, `jobs/spec_friedchicken*.py` |
| **Post 13: 9 cheesecake styles** | **DONE 10 Dec 2026: r1 FAIL (2/4/17), r2 FAIL (0/1/8), r3 PASS (0/0/4); delivered to Albert; on Hugging Face `recipe/posts/cheesecake/`.** D77-D80: one slice on the gold-rim plate, whole uncut cake on the cover (New York s23), 20 cm springform serves 10; Basque and Japanese bases edited out (Qwen). Backlog r3 minors: caption tip 1 'baked styles', card 06 knife tip repeats card 01, card 04 step 5 'zest' not 'peel', card 07 base 172 g after 10 whole biscuits. Photos about $1.60 | `content/cheesecake.json` (from `jobs/build_cheesecake_content.py`), `content/cheesecake_caption.json`, `slides/cheesecake/`, `assets/cheesecake/`, `dishes/cheesecake.md`, `jobs/spec_cheesecake*.py` |
| Skill (dish -> post) | **v0.7 (7 Dec evening): pre-flight + sections 0-9 + reference files 0-8; caption pack, delivery, review stop rule; account copy sent to Albert as a package** | `skill/SKILL.md`, `skill/references/`, `dishes/`, `skill/easy-recipes-post.skill` |
| Error catalogue (D16) | **Done: 130 errors, all 182 review findings classified (panna cotta + mousse rounds 1-4); every 'auto' / 'tool' entry proven by a test** | `skill/errors.yaml`, `skill/references/0_errors.md`, `tools/errors.py` |
| Hand-over for any agent (D17) | **Done** | `AGENTS.md`, `docs/WORKFLOW.md`, `docs/PROMPTS.md` (generated), `docs/LEARNINGS.md`, `docs/ALBERT_REQUESTS.md`, `review/prompts/` |
| Speck scanner | **Done** (base gate + post aid) | `tools/photo_check.py` |
| Content checker | **Done**: ratios, formats, °F, US measures (lists and text), lists vs method, enzyme fruits, caramel and cooling safety, synonyms, sieved purées and fruit yields, garnish lines, taglines | `tools/validate.py`, `tests/` (run `python -m pytest -q tests/`) |
| UK + US measures | **Done** (D14): US column generated and checked | `tools/us_measures.py` |
| Post gate: tests + independent review | **Done** (D15); precheck also fails any warning not listed in the content file's `accepted_warnings` | `tests/`, `tools/precheck.py`, `review/INDEPENDENT_REVIEW.md`, `review/prompts/`, `reviews/` |
| Caption pack (Section 8) | **Built 7 Dec**: caption, 5 hashtags, alt text for 12 slides, generated allergen line, posting steps. Review 7 FAIL (1 MAJOR: dark chocolate's caffeine; 7 MINOR), all fixed; review 8 PASS (4 MINOR, fixed); review 9 PASS (3 MINOR, fixed); **review 10 PASS (1 MINOR, see next steps) - READY TO POST 7 Dec 2026** | `content/pannacotta_caption.json`, `tools/caption.py`, `slides/pannacotta/caption.txt`, `alt_text.txt`, `POSTING.md` |
| Hand-over audit by a fresh agent | **Done 7 Dec**: READY WITH GAPS, 22 gaps; fixed all but the ones that need Albert (open questions below) | `docs/audits/handover_audit_2026-12-07.md` |
| Generic spec builder (any dish) | To build | today `jobs/spec_pannacotta.py` is panna-cotta specific |

## 2a. Open questions for Albert (catalogue E115 - add every "ask Albert" here; his answer becomes a D-row)

1. **House style for dishes that are not a dome in a sauce pool** (tiramisu, cheesecake, mousse in glasses). D4-D6
   lock "smooth dome ... in a pool of sauce" and `jobs/house_style.py` KEEP says "the same smooth dome shape". Keep the
   angle, background and gold-rim plate for every dish, and let each dish choose its serving form (square slice, glass)
   and whether there is a sauce? Needed before spending on a second dish.
   **Mousse: answered 7 Dec 20:05 - small glasses on the gold-rim plate (D20).** Other non-dome dishes: ask again.
2. **Panna cotta shape word**: the photos show a flat-topped pudding (dariole) shape; the cards now say "6 lightly oiled
   120 ml (½ cup) moulds" with no shape word. OK, or should the cards name a shape?
3. **Accepted photo polish on panna cotta** (all fine at phone size, reviewers flag them at 2-4x): coconut texture, matcha
   dust texture, espresso beans about a quarter of the top, pale flecks on card 01's caramel shard. Accept, or retake?
   **Coconut: answered 7 Dec 18:24 - keep it as it is (D18).** Matcha dust, bean size and shard flecks: not yet asked
   on their own (reviews call them fair at phone size).
4. **Confirmation rounds**: may a reviewer's own MINOR fix, applied word for word with tests and precheck PASS, skip the
   extra confirmation round? (Proposed in DECISIONS defaults; until he says yes, every change after a PASS gets one.)
5. ~~What next~~ - answered 7 Dec: the caption pack first (D19), built the same evening.
6. **Mousse card 04 crumb look** (review r2 #2, E61/E115): the crumb layer on top reads as crushed cookie at phone
   size but as round pellets (sprinkles) at 2x. Four photo attempts (v4-v8; folded crumbs always came out as polka
   dots; slab-like crumbs on the last try). Accept it as it is, or swap the garnish? Asked 7 Dec 2026.
7. **Spaghetti: the cover, and photo looks that pass at phone size but not at 2x** (reviews r1, r2): cover s51 is
   provisional (s7 / s23 / s88 the others). At 2x: bolognese mince as glossy beads, cacio e pepe pepper as round dots and
   rice-like pecorino (4 attempts each), aglio garlic as lacy discs, carbonara guanciale pile, puttanesca capers like
   peas, marinara tomato as raw-looking cubes, arrabbiata and aglio chilli flakes as sharp red cubes. The weakest two:
   cacio e pepe and carbonara strands show no creamy / silky coat although their taglines promise one. The cover (s51)
   has black flecks on a marinara with no pepper. Accept them, or retake any? Asked 8 Dec 2026.
8. **Omelette cover B7** (his pick, D31): at 2x it has small dark dots among the herb flecks (review r1#4).
   The clearest were retouched (RETOUCH.json); a few remain and read as herbs at phone size. Keep B7 as is, or use
   A51 / B51 (fewer dots), or retake? **ANSWERED 02:02: "Keep as is" (D32).**
9. **Thai curry cover: ANSWERED 17:42 "S7 is fine" (D43).** Still open: **card 08 whole shell-on prawns** (two photo runs drew head-on prawns, so the card lists 600 g whole with a 340 g peeled option). Asked 8 Dec 2026.

## 3. Next steps, in order
- Fried rice post delivered (8 Dec). No post queued: ask Albert for the next dish.
- **Biryani backlog** (r2 minors; a change needs a confirmation round): card 05 bay leaves - cook 2, lay the rest on the rice (E166) and "each topped with 2 bay leaves"; card 06 "the fried onions"; card 07 tagline peas; card 09 tip 1 "then combine"; card 08 frozen veg spit; card 01 saffron tip how/when (E167); card 04 prawns "tail on"; kofta charred look (accept); en dashes in cards 07/08 tips (E168); alt text Pick 2 drop "saffron", Pick 6 "pieces"; brief opening paragraph and SOURCES.md chilli line.
- **Omelette backlog** (r2 minors; any change to the post needs a confirmation round): card 07 tip 3 "a small basil sprig" (photo shows 4 leaves) and basil count; card 11 step 1 "spring onion whites" (+ time); card 09 line "Chorizo, sliced"; caption tip 3 "spring onion" not "onion"; brief row 06 dill, filling floor and cheese range; a general rennet note (mozzarella, goat's cheese, some cheddars); card 08 photo not turmeric-gold; card 10 step 5 names the 2 tips; card 10 line "Goat's cheese (pasteurised)".

0. **Spaghetti backlog (review r4, not blocking; any card change needs a confirmation round):** card 01 tip 2 "salt to
   taste" instead of "a pinch"; card 08 step 5 name the pot ("toss the spaghetti and pesto in the pot"); card 09 step 4
   end cue "until glossy" and tip 2 "salt to taste" (E151, E155, E157). Albert's answer to 2a question 7 (cover, photo
   looks) may bring retakes; batch these with them.
0. **Before the next post** (backlog from review 10, not blocking panna cotta):
   - `tools/caption.py` posting_md step 1: say "go by the title (every title is different and shows in the
     thumbnail); a tap also selects, so tap a wrong pick again to unselect"; describe the closing slide as "the grid of
     10 small panna cottas" (its heading is cut on a square tile). Update `test_posting_steps_say_how`. (E109, r10 #1)
   - Allergen detector gaps for future dishes (review 10 notes): "creamed coconut" / "coconut condensed milk" read as
     milk; amaretti need almond + egg; "peanut butter cups" lose the chocolate's milk and soy; branded snacks (Oreo,
     brownie, pretzels, brandy snaps) give nothing; praline should name its nut. Add rules + tests in
     tests/test_caption.py.

1. **Mousse post**: delivered 7 Dec. Ask Albert for the post link; after 48 hours read saves, sends and reach. Record his
   answer on the card 04 crumb look (2a question 6) as a D-row; if he wants a change, it needs a confirmation round.
2. **Generic dish pipeline**: one content file per dish that also holds the photo plan (base dessert, sauce, garnish
   per flavour), so `jobs/spec_from_content.py` can build the GPU spec for any dish. Panna cotta becomes the first file.
3. ~~Recipe writer rules~~ done in v0.2 (`skill/references/1-4`); add new dish ratios to `tools/validate.py` RULES.
4. **Finish the skill** (`skill/SKILL.md`) and re-propose it to Albert as an account skill after each big change.
5. Later: more dishes (tiramisu, cheesecake, mousse, crème brûlée...), a posting calendar, Reels.

- Thai curry r4 minors (backlog): card 01 tip says tear the basil, photo shows whole leaves; card 09 tip says scatter the peppercorns, photo shows a stalk; earlier accepted: sweet-basil look, beef cut shape, khao soi soup colour, drumstick end.

- Cookies r2 minors: FIXED 18:05 ET (Albert: "Fix"), confirmation r3 PASS (0/0/3). r3 minors (backlog): card 01 tip 3 no longer mentions the chips beside the stack; card 14 tip 2 should keep a few hazelnuts whole and say 'rub off the skins'; card 07 caramel reads soft at 2x.

- Dressings r4 minors (backlog): blue cheese tip 3 and raspberry tip 3 both say crumble with your fingers; three taglines pair sweet and tangy (02, 03, 07).

- Burgers r3 minors (backlog): mozzarella / brie unmelted in photos 06, 08; no visible burger sauce on 01; card 12 rest of the coriander unused; card 15 water not listed and buns not toasted; card 02 tip 2 repeats step 5; caption tip 3 'beef and lamb'; rennet notes on meat burgers; brief says fish; card 07 celery and Buffalo sauce wording.
- Fried rice r3 minors (backlog): card 11 tofu never turned (tip 2 says leave it); 'half the oil' on card 11; 'one wok' vs dry-pan toasting tips (cards 02, 05); list order (first-fried items under Add-ins); card 07 step 4 words the dome differently; soy allergen names out of card order (E195, caption.py); toasted sesame oil 5 g = 1 tsp is 10% short.
- Couscous r3 minors (backlog): card 02 chicken waits uncovered while the couscous cooks; card 03 tip 2 lacks 'eat within 24 hours'; card 10 spring onions not said to be sliced. Accepted: no salt and pepper line, cover's lone chickpea, list order.
- Fried chicken r2 minors (backlog): 'drain' without 'on kitchen paper'; cover 45-90 min (longest ~105); air-fryer wording varies, card 03 cayenne oil amount; card 11 whole lime in 150 g crema; card 10 salt listed under the dip; card 10 tip 2 needs the 75 °C cue (E208); cards 02/03/09 'with the dip'; card 02 spring onions not said sliced; '8 thighs and drumsticks' ambiguous (E209); card 07 'garlic mellows' is backwards (E210); 'Passata (tomato purée)' should be '(strained tomatoes)' (E211); caption tip 2 vs wings at 170 °C; card 06 salt tip wording.

## 4. Resume in a fresh workspace

```bash
# 1. this repo (private)
git clone https://github.com/alcharles1980-design/recipe-studio && cd recipe-studio
pip install --break-system-packages -r requirements.txt
# 2. headless Chrome for the slides: /usr/bin/google-chrome is used if present; otherwise `playwright install chromium`
#    and change executable_path in render.py
# 3. Hugging Face token (GPU jobs + storage). Never paste it into chat.
#    Any tool or person: Albert runs `hf auth login` on the machine (or sets HF_TOKEN in its environment); the scripts
#    read the saved login. Claude sessions: use the lab's key handoff:
#    clone alcharles1980-design/quant-research-lab, then follow its docs/RESOURCES.md:
#    Supabase connector SQL `select ops.key_handoff_mint('read');` then `python tools/resources.py restore --code CODE`
#    (needs ~/.config/aqa/public.env first - AQA's public anon key via the Supabase connector get_publishable_keys).
python render.py content/pannacotta.json          # re-render the post (needs assets/pannacotta/*.jpg - in git)
```

- Full-size photo PNGs and every job's outputs: Hugging Face dataset `Greattests/qrl-exp0070-job`, folder `recipe/`
  (`python jobs/launch.py fetch TAG results`). Rendered slides: `recipe/posts/<dish>/`. Code backup: `recipe/code/`.
- GPU: Hugging Face Jobs, `a100-large` ($2.50/h). Runs up to $1 may go ahead; above that ask Albert first.

## 5. Costs so far

About $2.90 of GPU time on 7 Dec 2026: five look tests (~$1.00), panna cotta v1 + v2 (~$0.45), covers v3 (~$0.08),
retakes v3-v7 after the reviews (~$1.35; each run under $0.50 worst case). A batched job of 12 edits takes about
4.5 minutes (about $0.19 on an A100 at $2.50 an hour).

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
- `review/prompts/` - the exact prompts to launch a full or a confirmation review.
- `AGENTS.md` - entry point for any agent or tool. `docs/WORKFLOW.md` - runbook with commands, times, costs.
- `docs/PROMPTS.md` - every prompt in use (generated by `tools/prompts_doc.py`). `docs/LEARNINGS.md` - faster ways
  and ideas. `docs/ALBERT_REQUESTS.md` - Albert's requests in order.
- `skill/errors.yaml` -> `skill/references/0_errors.md` - the error catalogue (`tools/errors.py`).
- `tools/photo_check.py` - speck scanner. `assets/<dish>/SOURCES.md` - where each published photo came from.
