# Learnings: faster and better ways (and what to try next)

Mistakes go in `skill/errors.yaml` (what NOT to do). This file is the other half: what worked, what saved time or
money, and ideas worth testing. Add a dated line whenever you find a better way; move an idea to "Proven" once it has
been used on a post.

## Proven (use these)

### Planning
- **Plan garnishes from the render list** (5_imagery 5.5a). The panna cotta post lost three review rounds to garnishes
  the image model cannot draw (coconut chips, lime zest, peeler shavings, wild berries). Choosing a garnish that
  renders is far cheaper than retaking it. (7 Dec 2026)
- **Write the dish's ratio RULES before the cards** so `validate.py` checks set, sweetness and portion from the first
  draft. (7 Dec 2026)

### Photos
- **One base, retouched once.** Make a clean base from the master, inpaint its specks, check it with
  `tools/photo_check.py base`, then edit every flavour from it. Fixing specks on the base fixes all flavours at once;
  fixing them per photo cost 4 review rounds. (7 Dec 2026)
- **Batch everything into one GPU job.** Model load is about 3 minutes; each edit about 14 seconds. Twelve edits in one
  job took 4.5 minutes (about $0.19). Put every retake, 2-3 seeds each, and prompt variants (a / b wording) in the
  same job. (7 Dec 2026)
- **Two wordings per hard garnish in one run** (e.g. coconut with and without zest) shows which way to go in one round
  instead of two. (7 Dec 2026)
- **Change the words to match a good photo** when the photo is realistic and the recipe can make it (snapped chocolate
  shards, halved pistachios). One text edit instead of more retakes. Only when the food stays right. (7 Dec 2026)
- **Inpaint small defects** (specks, a crumb) with OpenCV instead of regenerating: seconds, no GPU, the rest of the
  photo unchanged. (7 Dec 2026)
- **Size garnish against the top** ("each about one fifth of the width of the top") and **describe the finish**
  ("smooth all over with a glossy dark chocolate shell", "lying flat on the top"): these fixed beans and shards after
  several failed tries. (7 Dec 2026)
- **Crop every garnish at 2x before picking**: reviewers look at 2-4x; doing it first saves a round. (7 Dec 2026)

### Content and checks
- **Never type a US amount**: `us_measures.py fill`, and for amounts in tips, take them from `us_measure()`.
- **Every new fault becomes a validate rule + a test** the same day. By round 5 the checker caught 37 of 87 known error
  types automatically. (7 Dec 2026)
- **Tests build their own faulty case**, so improving the post never breaks a test (E123). (7 Dec 2026)

### Caption
- **Generate what can be generated**: the flavour list and the allergen line are built from the cards by
  `tools/caption.py`, so they cannot drift from the slides and need no checking by hand. Checking a typed list is
  slower and fails more often than not typing it. (7 Dec 2026)
- **Write posting steps from what the poster sees** (pictures in pick order, numbers printed on the slides), never
  from file names: three review rounds went on this. (7 Dec 2026)
- **Write alt text from the photo, not the recipe** (sauce colour, garnish, counts as seen at 2x). (7 Dec 2026)

### Review loop
- **Run the reviewer in the background and prepare the delivery meanwhile** (contact sheets, skill package): saves
  10 minutes a round. (7 Dec 2026)
- **Give the reviewer the list of deliberate changes** since the last round, so it does not report them as errors and
  checks them closely instead. (7 Dec 2026)
- **Confirmation rounds are short** (about 6 minutes): list each change precisely (card, field, old -> new).
- **Tag findings with error ids and `ingest` them**: filing what was learned takes a minute instead of a manual pass.
  (7 Dec 2026)

### Hand-over
- **A cold-start audit by a fresh agent** (`review/prompts/handover_audit.md`) found 22 gaps that no post review
  could see: a runbook command that would fail, panna-cotta-only code, missing food-safety rules, stale advice,
  "auto" claims no test proved. Run one after any big process change and before a new dish. (7 Dec 2026)
- **Never run a writing command on the post while a review is running** (E128); read-only checks are fine. Do docs
  and tool work in parallel instead. (7 Dec 2026)

## Ideas to try next (not yet proven)
- **From the research report (7 Dec 2026)**, in its suggested order: Qwen3-VL (Apache 2.0) photo-vs-card QC on an
  L4 job; OCR (Tesseract / PaddleOCR) of rendered slides against the content file; Reels with Wan 2.2 TI2V-5B
  (Apache 2.0) + FFmpeg/MoviePy + Kokoro TTS + faster-whisper + ACE-Step 1.5 music; BiRefNet + Real-ESRGAN for
  retouching; FLUX.2 [klein] 4B (Apache 2.0; NOT the 9B, which is non-commercial) as a second generator; a nightly
  insights job (sends/reach, saves/reach). Avoid: FLUX.1-dev, SUPIR, F5-TTS, XTTS-v2, MusicGen weights, HunyuanVideo
  (licence excludes the UK and EU), instagrapi and any private-API or engagement bot.
- **A 10-slide 4:5 variant** of the template if posting is ever automated (the API's carousel limit).
- **A vision-model pre-check of each photo** against its card (garnish identity, count, size, specks), run on Hugging
  Face before the human review, e.g. an open VLM (Qwen2.5-VL) given the garnish line and tip. Could catch E60-E68
  before a reviewer does. Estimate first: one small GPU job per post.
- **A garnish library**: pre-generate each "renders well" garnish once, on the clean base, with its winning wording,
  so new dishes reuse tested wording.
- **Generic spec builder**: the content file holds the photo plan, `jobs/spec_from_content.py` builds the GPU spec for
  any dish (HANDOVER next steps).
- **First-round PASS target**: track `python tools/errors.py metrics`; if a new dish still needs more than 2 rounds,
  look at which stage its findings came from and strengthen that stage's checklist.
- **Caption writer** (Section 8) with the allergen line built from the lists automatically (E100).
- **Proposed rule, awaiting Albert's OK**: a reviewer's own MINOR fix applied word for word, with tests and precheck
  PASS, needs no extra confirmation round (E110).

## Mousse (7 Dec 2026)
- The glass serving form works first time with Z-Image-Turbo: 3 of 3 masters and 4 of 4 covers show one clear tumbler,
  centred on the gold-rim plate, mousse to about 1 cm below the rim, dollop + two shards. Masters job: 118 s on
  a100-large (about $0.08).
- `photo_check.py base` reads a mousse's tiny air pockets against the glass as specks (6 on master s23, all bubbles).
  Judge a mousse master by eye at 2x; run the BASE gate on the clean ivory base, where a speck is a real flaw.
- A ganache + whipped cream mousse photographs medium cocoa brown, not near-black: that is how the real dessert looks
  (the cream lightens it), so the card stays "dark chocolate" and the photo is right.
- Faster: one masters job (3 masters + 4 covers, 2 min of GPU), one clean-base job, then ONE edit job with 3 seeds for
  every flavour (27 edits in about 8 minutes, $0.40). Retakes only for what failed (8 flavours, then 2).
- Seed 0 of the edit model corrupted every frame from the glass base (background turned to coloured blocks); seeds 1-3
  were clean. `photo_check.py edits` now flags it (background noise ~34 vs ~2.5).
- When a photo keeps showing something true to a simpler recipe (skin flecks from unsieved berries, 4 mango cubes),
  change the card to match rather than retaking: cheaper, and the cook's job gets easier.
- Whole mousse post photos: $0.08 + $0.10 + $0.40 + $0.35 + $0.15, about $1.10 over 5 jobs, none above $0.63.

## Omelette post (8 Dec 2026)
- For a dish whose surface texture matters (egg), one text-to-image master per flavour, all on the card-01 seed (51),
  beat edits from a clean base: 33 Z-Image masters in one job (~6 min, about $0.25) gave the natural egg of card 01
  and the same framing; the edit route took 3 jobs (~$1.10) and still left a honeycomb mesh at 2x (E159).
- Read every house-style phrase for "no / not / without" before the first job: "with no browning" browned every master (E75).
- Edit seeds: the corrupted seed depends on the base (seed 0 for the glass base, seed 2 for the omelette base); run 3 seeds.
- `jobs/build_omelette_content.py` writes the content file from shared step strings, so the same action has the same
  words on every card; edit it and re-run instead of hand-editing 12 cards.
- White strays (a feta crumb on the plate) are invisible to the dark-speck check: look at the plate at 2x and use
  `retouch.py --ellipse`.
- Whole omelette photos: masters 2 jobs + clean 2 + edits 2 + flavour masters 1, about $1.90 over 7 jobs, none above $0.63.

## Biryani post (8 Dec 2026)
- One Z-Image job drew all 12 flavours x 3 seeds + 4 covers in about 5 minutes ($0.25): per-flavour masters from the start
  (the omelette lesson) - 11 of 12 right first time.
- Minced meat will not render (E164): plan mince as kofta; ask Albert after the second failed job.
- Shared steps in the content builder: one string change fixes all 12 cards, but a step over ~104 characters wraps to 3
  lines and shrinks every method box - re-render after any change to a shared step.
- Whole photos: biryani_v1 + keema retake + kofta, about $0.80.

## Thai curry post (8 Dec 2026)
- If the A100 queue sits in SCHEDULING for 10+ minutes, cancel and relaunch on h200 ($5/h; 10-minute timeout = $0.83):
  it ran at once.
- Z-Image will not draw peeled prawns (head-on on 7 of 7 seeds, even with "headless ... tail shell" wording): plan cards
  with whole prawns, or skip prawns on top.
- Savoury posts bring allergens desserts never had: fish sauce, soy sauce (soy + gluten), shop-bought stock (celery),
  crispy shallots (flour), panang / massaman pastes (peanuts), curry pastes (shrimp). All are caption.py rules now
  (E179) - three review rounds each found one more; check every shop-bought item's label contents before round 1.
- The paste can be fried in 3 tbsp of coconut milk instead of oil (Thai method) - frees a list line when a card is full.
- Photos: thaicurry_v1 (A100) + khao soi + retake1 (H200), under $2 worst case by their timeouts.

## Cookie post (8 Dec 2026)
- One Z-Image job drew 15 cookies x 3 seeds + 4 covers (cookies_v1, A100, under $0.83); every garnish rendered first
  time. Seed 51 tends to stack 4 cookies when asked for 3: pick seeds 7 / 23.
- Validator portion and sugar for cookies count the dough list only (add-ins are the second list): ranges 25-45 g, 15-35%.
- "Salted butter" matched the salt density (word start 'salt'): add specific keys above general ones and re-run the
  regression on every earlier content file (0 changes).
- Tools find slides/<dish> from the dish name, the renderer from the file name: keep them the same ('Cookies').
- 13-15 cards close on a 5 x 3 grid (render.py); 12 or fewer are unchanged.

## Salad dressing post (8 Dec 2026)
- One Z-Image job drew 15 salads + jugs x 3 seeds + 4 covers (dressings_v1, under $0.83), all right first time on seed
  23; a colourful cover was a second small job (dressings_covers, 8 images).
- A dressing post lists its photo's salad as "To serve" (quantity 'to serve'; validate, us_measures and render accept it).
- Food safety to check on every savoury post: frozen vegetables and berries eaten uncooked (E188, now a validate FAIL),
  storage times for raw garlic / shallot / ginger in oil, shop-bought mayonnaise for no raw egg, tinned vs frozen corn.
- Caption label notes now cover sulphites (wine vinegars, balsamic, mustard, gherkins, dried fruit), miso barley,
  mayonnaise mustard, honey for under-1s, and rennet in feta, blue and goat's cheese.

## Burger post (8 Dec 2026)
- Z-Image draws a beef patty for most non-beef burgers (prawn, halloumi-mushroom, salmon) and will not draw a smashed
  patty; cooked salmon came out raw-looking on 7 seeds over 2 runs. Plan burgers around beef, lamb, pork, chicken,
  turkey, bean and falafel patties, and ask Albert after the second failed run (D57, D58).
- us_measures: a longer density key that contains the first match wins ('ground coriander' over 'coriander'); test
  every new key with the regression over all earlier content files.
- FSA wording for every mince card: "until no pink is left in the centre"; beansprouts ready-to-eat or cooked.

## Fried rice post (8 Dec 2026)
- Z-Image draws a fried-rice dome cleanly on the first run (seed 23 good for 10 of 11); chicken comes out as glazed slices,
  not cubes or mince - write the card to the photo.
- A fried egg's yolk is always drawn glossy and runny, even with "fully cooked, firm, matte" wording (2 runs): plan for
  British Lion eggs (D63) or a different topping.
- Review lessons: frying is the rice's one reheat (leftovers: chill within 1 hour, eat cold within 24 hours, never reheat
  again - E191); crushed garlic goes in for the last minute on high heat (E194); a step that cooks something in a full wok
  must say where the rice goes first.
- Method boxes shrink when the 5 steps wrap to more than about 9 lines: one-line steps (under ~58 characters) buy room.

## Couscous post (10 Dec 2026)
- H200 beats A100 on cost when the A100 queue is busy: 37 images in 224 s = $0.31 (couscous_v1h).
- Z-Image draws couscous as round pearl-sized beads whatever the wording: plan giant couscous (D69), or check the grain
  variety at 2x before writing any method (E198). Naming "giant couscous pearls" made a mix of fine grains and big balls;
  the original "tiny grains" wording draws even pearls.
- It draws braised chunks for lamb mince (2 runs): diced lamb works first time (D70). Ask for "slim, pale ivory,
  teardrop-shaped" pine nuts or they look like peanuts.
- 10 Dec: jobs failed mid-download (httpx2 2.13 + the image's old brotli). launch.py now upgrades brotli in every job.

## Fried chicken post (10 Dec 2026)
- Z-Image draws drumsticks for "fried chicken" even with "boneless, no bones" wording; "bites" / "nuggets" gives rounder
  pieces but bone ends still show at 2x. Check bones at 2x before asking Albert to approve (my first pick check missed
  them; review r1#1). Strips ("tenders") and popcorn bites come out truly boneless.
- Plan the frying card around two steps: heat (pan size, third full, temperature on a thermometer) and fry (batches,
  turning, golden, no pink, 75 °C at the bone for bone-in, drain on kitchen paper).

## Cheesecake (10 Dec 2026)
- Z-Image draws a biscuit base under any cheesecake slice, even 'crustless'. Fix with a Qwen removal edit (one per-item `src` photo in the edit spec), then check the plate: the first edit left a cream pool, a second edit cleaned it.
- A new density unit needs its own branch: ('tbsp', g) was read as per cup (E212). Whole items get ('each', g) so fill writes a count (E214); fill overwrites hand-set US cells.
- The method box holds about 9 lines at ~57 characters; one-line steps ("Oven off; cool 1 hour, door ajar; chill 4 hours.") save the fit.
