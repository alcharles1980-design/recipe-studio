# 5. Imagery: the photos

Goal: every photo looks like one shoot, matches its recipe exactly, and is safe to post (licence, AI label).

## 5.1 House style (locked - DECISIONS D4-D6; prompts only in `jobs/house_style.py`)
- Seamless plain warm ivory-cream background and tabletop of the same colour, no props.
- Camera about 35 degrees above the table; the plate a wide oval, centred, filling about 85% of the width.
- Soft diffused daylight from the upper left; a soft natural shadow under the plate.
- **Plate: wide shallow ivory porcelain coupe plate with a thin gold rim** (every dish).
- **Serving form: smooth dome** for panna cotta; each new dish defines its form in `dishes/<dish>.md`.
- The dessert stands in a wide, even, glossy pool of its sauce; a small, precise garnish on top.
- **Covers: the whole dessert, untouched - no spoon, no bite.**
- Hyper-real, Michelin-style restraint, but a garnish a home cook can copy.

## 5.2 Shot list per post
| Shot | Size | How many | Model |
|---|---|---|---|
| Master = card 01 flavour | 1792 x 896 (2:1) | 3 seeds | Z-Image-Turbo, 9 steps |
| Covers (card 01 flavour, whole) | 1440 x 1152 (5:4) | 4 seeds | Z-Image-Turbo |
| Cards 02-N | 1792 x 896 | 2-3 seeds each, one batched job | Qwen-Image-Edit-2511 + Lightning 8 steps, edited from the retouched clean base |

Editing from one master keeps plate, light and angle identical across the post.

## 5.3 The photo must match the recipe
For every card, write the photo plan from the recipe, never the other way round:
- **Dessert look**: colour the ingredients would really give (150 g raspberry purée in about 800 g cream = soft
  pink, not magenta), texture (satin, glossy), and "a perfectly smooth, even, uniform colour" unless the recipe has
  vanilla seeds (not "no specks": negations backfire, E75).
- **Sauce**: the sauce in the list, its real colour and gloss.
- **Garnish**: exactly the garnish line(s) of the list - same items, small count (1-3 elements).
- Nothing in the photo that is not in the recipe; nothing in the garnish line that is missing from the photo.

## 5.4 Prompt anatomy
- **Master** (`house_style.master_prompt(dessert, sauce, garnish, extra)`):
  "A dessert: {form + flavour + colour + texture}, {plate}. It stands in a wide, even, glossy pool of {sauce}...
  {garnish}" + camera and format text from house_style.
- **Edit** (`house_style.edit_prompt(dessert_look, sauce, garnish)` + KEEP):
  "Change only the dessert, its sauce and its garnish. The dessert becomes {look}. The sauce pool becomes {sauce},
  the same size and shape. Replace everything on top with {garnish}" + "Keep everything else exactly the same..."
- **Cover extra**: "The dessert is whole and untouched, with no spoon or cutlery anywhere in the frame."

## 5.5 Prompt lessons (add new ones as they are learned)
- Say what you want; leave out what you don't. Negations backfire ("not crossed" gave crossed vanilla pods; "with no
  browning" gave brown patches on every omelette - say "an even pale lemon-yellow all over" instead). Read every new
  house-style phrase for "no", "not", "without" before the first job.
- Omelettes: Z-Image draws the French rolled oval (one open end) for "folded in half into a half-moon" as well;
  show each filling at that open end ("... show from the open end of the omelette").
- The cover is scanned for specks too (`photo_check.py post`, COVER_BAND; E62). Herb flecks hide dark dots from the
  scan: look at the cover at 2x.
- Minced meat does not render (bolognese beads; keema drawn as chunks on 7 seeds): plan mince as meatballs (kofta) or
  a smooth sauce (E164).
- The keep line of an edit names the surface texture and the exact form (E159): an unnamed egg surface became a
  honeycomb mesh and 4 of 11 omelettes opened into half-moons. Pick at 2x for texture and shape, not only garnish.
- No camera or lens hardware words (they put cameras in the picture).
- "A spoonful of ..." adds a spoon: say "a small dollop ... on top".
- Chopped nuts: "roughly chopped ... irregular green and pale-yellow shards with a little skin" (else peas).
- Flavours edited straight from the vanilla master keep its seed specks: edit from the retouched clean base (E79, E62).
- Natural colours: "soft, muted, natural ... (not neon)".
- Fruit and nut flavours made from the vanilla master keep its specks unless the look says "a perfectly smooth,
  even, uniform colour".
- Give garnish counts in words that match the tips: "exactly three ... coffee beans".
- Describe garnish the way the card says to make it. Chocolate: snapped shards (flat, angular) render well; peeler
  shavings and curls never did (tempered tubes, loops, a plaque, then big shards - catalogue E01), so the card now says
  "Snap a thin bar ... into small triangles". White chocolate: "one small, thin, flat, irregular snapped piece ...
  lying flat on the top" (a standing "shard" gave an embossed block, then a cheese-like wedge).
- Coconut chips never came out right (rings, crisps, brain texture): use toasted desiccated coconut, "a small, neat
  sprinkle". Small wild berries also fail (they come out cultivated-size): call them blueberries.
- Chocolate-coated coffee beans: "small ... smooth, glossy, dark chocolate shell, slightly oval, each about one fifth
  of the width of the top" (else truffle-sized balls or plain roasted beans).
- Non-vanilla flavours: edit from a CLEAN base (vanilla master with specks and garnish removed), never straight from
  the vanilla master (`spec_pannacotta.py --chain-clean`).
- Garnish quantity in the photo must fit the listed amount per serving (a few pieces, not a heap).
- Round 3 (7 Dec 2026): chopped pistachios came out like candy blocks: add "natural roasted kernels, matte,
  unglazed ... thin papery purple-brown skin". Desiccated coconut came out like rice and zest like chives: "fine, dry,
  golden-brown shreds, as fine as grated parmesan" (better, still a little rice-like at 2x); the "wisps of lime zest"
  wording gave a dill sprig, so zest is off the photo (v7). Matcha crust ran
  down the sides: "on the flat top surface only, with the sides left smooth and clean". Size garnish against the
  top: "each bean only about one fifth of the width of the top".
- Lime zest as a garnish never worked (chives, then a dill sprig): leave it off the photo and the "to finish" line.
  Chocolate-coated beans came right with "smooth all over with a glossy dark chocolate shell"; the matcha shard
  with "one small, thin, flat ... piece lying flat on the top" (v7).
- When the photo shows something the card can't make, change one or the other: the dark chocolate card now says
  "Choc shards" and "snap a thin bar into small triangles" to match its photo.
- The clean base had 3 tiny specks that carried into every flavour made from it. Look at the base at 2x before any
  edit run, and retouch specks first (OpenCV inpaint; `results/00_clean_r.png` is the retouched base, on Hugging Face
  as `recipe/pannacotta_v6_00_clean_r.png` and `recipe/pannacotta_v7_00_clean_r.png`; its spots are in
  `assets/pannacotta/RETOUCH.json`, re-doable with `tools/retouch.py`).

## 5.5a Garnish render list (catalogue E01) - choose from "renders well" when planning the dish
| Renders well (tested wording in 5.5) | Avoid, or test with 3 seeds before planning around it |
|---|---|
| fresh raspberries, whole blueberries, one small mint leaf | wild (small) berries - come out cultivated size |
| small neat mango cubes | lime / lemon zest - chives, then a dill sprig |
| roughly chopped natural roasted pistachio kernels (the panna cotta wording, word for word; worked on mousse v5 s3) | "halved ... pistachio kernels" on a mousse - whole nuts in their shells, twice (E133) |
| snapped dark chocolate shards (flat, angular) | peeler shavings or curls - tempered tubes, loops, a plaque |
| chocolate-coated coffee beans, "smooth all over ... one fifth of the width of the top" | plain "coffee beans" - roasted, creased |
| one thin, flat white chocolate piece "lying flat on the top" | a standing white chocolate shard - a cheese wedge |
| caramel brittle shard, flaky sea salt | coconut chips - rings, brain texture |
| passion fruit pulp with seeds (a small dollop) | heavy dustings - crust and dots down the sides |
| toasted desiccated coconut (reads a little like rice at 2x; fine at phone size) | |
| a light dusting of cocoa | |
| whipped cream dollop + 2 snapped dark chocolate shards (mousse master, 3 of 3 seeds) | "chocolate sandwich cookie" alone - a famous brand's embossing (E134) |
| one thin half-moon slice of fresh lemon standing behind a cream dollop (mousse, 3 of 3) | "fine velvety texture" for a mousse - dark dots that read as seeds (E132) |
| one fresh dark red cherry with its stem (mousse, 3 of 3; check the stem stays inside the slide crop) | "crumbly bits ... swirled unevenly" for cookies & cream - cow-print blotches |
| a sandwich cookie with "two plain, smooth, flat dark chocolate wafers" (no brand pattern; v4 s3) | |
| thin layer of coulis / caramel / purée / compote on top of a glass (mousse, 3 of 3 each) | |
| pasta in a gold-edged bowl: a twirled nest, basil sprig, 4 red chilli rings, 3 whole olives, chopped parsley, thyme sprigs "with tiny, round, soft green leaves" (spaghetti) | "fresh thyme leaves" - rosemary-like needles; "crisp guanciale cubes" - pale cheese-like cubes (say "golden-brown fried ... browned edges") |
| toasted pine nuts "small, slender and teardrop-shaped, lightly golden-brown on their edges" (spaghetti v5 s2) | "thin, crisp, golden-brown fried garlic chips" - big lacy discs like frico (v5); ragù "smooth, slow-cooked, meat broken down" - glossy beads again (v6); cacio pepper "finely ground grey-black ... soft dusting" - still round dots (v6); capers - green peas |
| guanciale "crisp, golden-brown fried pieces with browned edges" (spaghetti v4) | minced beef in ragù - round pellets like beans (twice); cracked pepper - poppy-seed dots (twice); a simmered tomato sauce - raw diced tomato cubes (E145) |
Add every new garnish tried to this table with its result.

## 5.5b Desserts in a glass (mousse, 7 Dec 2026)
- Serving form: `GLASS` and `KEEP_GLASS` in `jobs/house_style.py`; masters with `glass_master_prompt`, edits with
  `glass_edit_prompt` (change only the mousse, its top layer and its garnish).
- Mousse look: "an airy X mousse in a soft <colour>, smooth and creamy against the glass like softly whipped cream,
  with a perfectly even colour" (E132). For a fruit mousse with a purée top add "paler than the purée on top".
- Edit seeds start at 1: seed 0 corrupted every frame from the glass base (E131); run
  `python tools/photo_check.py edits results/<tag>/edits` after every edit job.
- The speck scanner reads a mousse's air pockets as specks: judge mousse masters and picks by eye at 2x; the BASE gate
  still runs on the clean ivory base.
- Blended, unsieved fruit shows skin or seed flecks in the photo: if the photo has them, the card blends without
  sieving and says so in a tip (blueberry, cherry, strawberry).

## 5.6 Quality check - every image, pass or redo
- [ ] Same form and size as the master; dome smooth and intact.
- [ ] Gold-rim plate, cream background, same angle and light.
- [ ] Sauce pool even and the right colour; garnish matches the list.
- [ ] Colour natural and right for the ingredients; no specks unless vanilla.
- [ ] No extra objects (spoons, cameras, hands, props), no text, no warped shapes or doubled garnish.
- [ ] Cover: whole dessert, no spoon, no bite.
- [ ] Every garnish cropped at 2x: it reads as what the card says (E61), the count matches the tip (E60), the size
      fits the top (E63), dusting stays on top (E68), no flecks that look like seeds or nuts (E66), nothing stray (E67).
- [ ] The base image passed `python tools/photo_check.py base` before the edit run (E62).
Redo a failed card with a new seed (about 15 s); after 3 tries, reword the prompt and record the lesson.

## 5.7 Run, review, store
- Spec -> `python jobs/launch.py launch TAG jobs/studio_job.py 900 a100-large SPEC.json` (about $0.20; worst case
  $0.63). Over $1: ask Albert first.
- Contact sheet with `jobs/sheet.py`; send it to Albert with the cover options; he picks the cover.
- Approved set -> `assets/<dish>/NN_<short>.jpg` (JPEG quality 92) and `cover.jpg`; full PNGs stay on Hugging Face.

## 5.8 Licences and labels
- Models: Z-Image-Turbo, Qwen-Image-Edit-2511, Lightning LoRA - all Apache 2.0 (commercial use allowed).
- Never use FLUX.1-dev / FLUX.2-dev (non-commercial).
- Photorealistic AI images: post with Instagram's AI label on (rule from 2 Dec 2026).
