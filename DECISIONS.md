# Decisions (Albert's choices, newest last)

Each line is something Albert decided. Change one only when he asks; add new ones at the bottom with the date.
Review images for each step are in `docs/review/`.

| # | Date (ET) | Decision | Notes |
|---|---|---|---|
| D1 | 7 Dec 2026 00:54 | New Instagram account sharing recipes as carousel recipe cards, own branding; a skill turns "this dish" into a full post | From a reference post (10 panna cotta variations) he liked; see docs/REFERENCE_FORMAT.md |
| D2 | 7 Dec 2026 00:59 | Images first; use his Hugging Face account for generation ("a complete solution") | Z-Image-Turbo + Qwen-Image-Edit-2511 (+ Lightning LoRA), all Apache 2.0 |
| D3 | 7 Dec 2026 01:19 | Cream look | Kitchen setting tried next (hyper-real, Michelin plating but home-realistic) |
| D4 | 7 Dec 2026 01:33 | **Follow the reference post's angle and format**: seamless cream background, high three-quarter view, plate filling the width, dessert in a sauce pool, garnish on top. Own plating style. | Replaced the kitchen setting (review 3 vs 4) |
| D5 | 7 Dec 2026 01:39 | **Plating: smooth dome on a plate with a thin gold rim** | Over the flower mould + ribbed rim and the fluted ring + scalloped plate |
| D6 | 7 Dec 2026 02:00 | **Covers: no spoon, no bite taken** | |
| D7 | 7 Dec 2026 02:00 | Save the work to a GitHub repo | `alcharles1980-design/recipe-studio` (private), created by Albert |
| D8 | 7 Dec 2026 02:06 | **Panna cotta cover = covers v3, seed 23** | `assets/pannacotta/cover.jpg` |
| D9 | 7 Dec 2026 02:08 | **Brand name "Easy Recipes Made Simple", handle Easy_Recipes_Simple** | Shown as @easy_recipes_simple (Instagram shows handles in lower case) |
| D10 | 7 Dec 2026 02:18 | Loves the layout. Cover must say **Recipe Cards**, show an **Easy / home recipe** icon, **how much time**, and **swipe for the full recipe cards** | Built: pill label, three gold-icon badges (Easy, time, number of cards), swipe cue |
| D11 | 7 Dec 2026 02:25 | **Fonts: theme A, Classic (Playfair Display + EB Garamond)** | B Bodoni+Jost, C Cormorant+Pinyon, D DM Serif+Manrope kept in render.py as options |
| D12 | 7 Dec 2026 02:25 | **Save everything in the repo so another AI can pick up and keep updating the skill** | HANDOVER.md, this file, skill/SKILL.md |
| D13 | 7 Dec 2026 02:27 | **Rename the "Chef's Notes" panel to "Quick Tips"** | Albert said "Quick Tip"; plural used because each card has three tips. Label set by `tips_label` in the content file (default "Quick Tips") |
| D14 | 7 Dec 2026 02:39 | **Quote both measurements, UK and US, side by side on the recipe cards** | Ingredient lists have UK (grams) and US (cups / tbsp / tsp; oz for chocolate) columns; counts and "to finish" span both; temperatures already °C with °F; grams in tips get the US measure in brackets. Conversions by `tools/us_measures.py` (USDA, King Arthur chart, Knox), checked by `tools/validate.py` |
| D15 | 7 Dec 2026 02:44 | **Every recipe post is tested and cross-checked by an independent agent before posting, so nothing is missing**; keep the skill in the repo up to date | `tests/` + `tools/precheck.py` (automated), `review/INDEPENDENT_REVIEW.md` (fresh agent brief), reports in `reviews/`; skill Section 7 |
| D16 | 7 Dec 2026 04:42 | **A comprehensive error checklist, used from the start of every post and updated after every review, so the skill learns and the work gets shorter** | `skill/errors.yaml` (source) -> `skill/references/0_errors.md`; `tools/errors.py` (checklist, review, ingest, metrics, check); pre-flight in SKILL.md; reviewers tag findings with error ids |
| D17 | 7 Dec 2026 04:52 | **Every prompt and instruction saved in the repo so any AI agent, tool or system can pick the work up at its current stage; keep learning faster and better ways** | `AGENTS.md`, `docs/PROMPTS.md` (generated), `docs/WORKFLOW.md`, `docs/LEARNINGS.md`, `docs/ALBERT_REQUESTS.md`, `review/prompts/` |
| D18 | 7 Dec 2026 18:24 | **Keep the coconut photo (card 05) as it is** | Answers open question 3 for the coconut; the other accepted polish (matcha dust, bean size, shard flecks) stands as reviewed |
| D19 | 7 Dec 2026 17:50-18:24 | **Caption pack for panna cotta before the next dish** | Section 8 built: `content/pannacotta_caption.json`, `tools/caption.py`, `skill/references/8_caption.md` |
| D20 | 7 Dec 2026 20:05 | **Mousse post: served in small glasses on the gold-rim plate**, same cream background, angle and light | Answers HANDOVER open question 1 for mousse; other non-dome dishes still ask |
| D21 | 7 Dec 2026 20:05 | **Mousse without eggs** (whipped cream, set by chocolate or gelatin) | No raw-egg risk (E58) |
| D22 | 7 Dec 2026 20:05 | **Mousse flavours**: Dark Chocolate, White Chocolate & Raspberry, Salted Caramel, Cookies & Cream, Strawberry, Lemon, Mango, Blueberry, Pistachio, Cherry | Card 01 = Dark Chocolate |
| D23 | 7 Dec 2026 22:55 | **Spaghetti post: served in a shallow pasta bowl** (wide ivory bowl with a gold rim), same cream background, angle and light | Answers HANDOVER open question 1 for pasta |
| D24 | 7 Dec 2026 22:55 | **Spaghetti sauces**: Marinara, Bolognese, Arrabbiata, Puttanesca, Carbonara, Alfredo, Cacio e Pepe, Basil Pesto, Aglio e Olio, Creamy Mushroom | Card 01 = Marinara |
| D25 | 7 Dec 2026 22:55 | **Carbonara with pasteurised eggs** (classic method, the hot pasta sets the sauce) | Raw-egg rule E58 |
| D26 | 7 Dec 2026 22:55 | **Spaghetti recipes serve 4** (400 g dry spaghetti) | Desserts stay at 6 |
| D27 | 8 Dec 2026 00:49 | **Omelette post: folded French-style on the gold-rim plate**, a little filling showing at the edge, small garnish on top; same background, angle and light | Answers HANDOVER open question 1 for omelettes |
| D28 | 8 Dec 2026 00:49 | **12 omelettes** (Albert: "make it 12 variations"): French Herb, Cheddar, Ham & Cheese, Mushroom & Gruyère, Spinach & Feta, Smoked Salmon & Dill, Tomato, Mozzarella & Basil, Masala, Chorizo & Pepper, Asparagus & Goat's Cheese, Denver, Bacon & Cheddar | First post with 12 cards (14 slides); the 10-per-post default does not bind |
| D29 | 8 Dec 2026 00:49 | **Eggs just set** - soft but cooked, safe with ordinary eggs | Raw-egg rule E58 |
| D30 | 8 Dec 2026 00:49 | **Spelling "Omelette"** (UK, house style); one 3-egg omelette per card, serves 1 | Albert wrote "omelets"; asked, chose UK |
| D31 | 8 Dec 2026 01:15 | **Omelette cover: B7** (job omelette_v2, `cover_b_s7`: French oval, whole, chives on top) | Albert picked from A51 / A7 / B51 / B7; the French oval fold stands (he did not ask for a half-moon) |
| D32 | 8 Dec 2026 02:02 | **Omelette cover B7 kept as retouched** ("Keep as is"): the few dark dots left among the herb flecks stay | Review r1#4 asked; the clearest dots were already retouched (RETOUCH.json) |
| D33 | 8 Dec 2026 02:12 | **Biryani post: a neat mound on the gold-rim plate**, saffron-and-white rice with the meat or veg showing, small garnish on top; same background, angle and light | Albert picked from mound / pasta bowl / moulded dome |
| D34 | 8 Dec 2026 02:12 | **12 biryanis**: Chicken, Lamb, Keema (lamb mince), Prawn, Fish, Egg, Paneer, Vegetable, Mushroom, Chickpea, Kolkata-style chicken with potato, Beef | "These 10 + 2 more (12)" |
| D35 | 8 Dec 2026 02:12 | **Method: layered and steamed on the hob** - part-cooked rice layered over the curry, covered and steamed on low | Chosen over one-pot: white and saffron layers |
| D36 | 8 Dec 2026 02:12 | **Serves 4**, 300 g (1⅔ cups) basmati per card | Albert |
| D37 | 8 Dec 2026 02:40 | **Card 03 Keema -> Kofta biryani** (lamb mince rolled into small meatballs) | The image model drew chunks, not mince, on 7 tries over 2 jobs; Albert chose Kofta |
| D38 | 8 Dec 2026 02:40 | **Biryani cover: S51** (job biryani_v1, `cover_s51`) | Albert |
| D39 | 8 Dec 2026 03:05 | **Biryani saffron is optional**: the cards stay without a saffron line; the yellow grains come from the masala as the layers are folded; the caption names saffron as an optional extra; card 01 drops "saffron rice" | Review r1 #3 asked; Albert chose optional over a line on every card |
| D40 | 8 Dec 2026 16:09 | **Thai curry post: curry in the gold-rimmed shallow bowl with a neat dome of jasmine rice**, small garnish on top | Albert |
| D41 | 8 Dec 2026 16:09 | **12 curries**: Green Chicken, Red Beef, Massaman Beef, Panang Beef, Yellow Chicken, Red Duck, Green Prawn, Red Prawn & Pineapple, Jungle Pork, Pumpkin Red, Green Tofu & Veg, Khao Soi | "These 12" |
| D42 | 8 Dec 2026 16:09 | **Shop-bought curry paste**; **serves 4** (one 400 ml tin of coconut milk per curry) | Albert |
| D44 | 8 Dec 2026 17:16 | Cookies photo look: **a stack of 3 cookies on the gold-rim plate** (cream background, house angle); cover = whole cookies, no bite | Albert |
| D45 | 8 Dec 2026 17:16 | **15 cookies**: Chocolate Chip, Double Chocolate, White Choc & Raspberry, Oatmeal Raisin, Peanut Butter, Snickerdoodle, Salted Caramel, Lemon Crinkle, Red Velvet, Ginger Molasses, Matcha White Choc, Cranberry Pecan, S'mores, Hazelnut Chocolate, Speculoos (17 slides; the app allows 20) | Albert |
| D46 | 8 Dec 2026 17:16 | **One chewy base dough** (card 01), the others change sugar, flour or add-ins; **makes 16** | Albert |
| D43 | 8 Dec 2026 17:42 | Thai curry cover **S7** (the delivered post is unchanged) | Albert |
| D47 | 8 Dec 2026 17:42 | Cookies cover **C88**; the 15 cookie photos (cookies_v1 seed 23, speculoos seed 7) **approved** | Albert |
| D48 | 8 Dec 2026 18:44 | Salad dressings photo look: **a small neat salad on the gold-rim plate, dressing drizzled on it, a little glass jug of the dressing beside** | Albert |
| D49 | 8 Dec 2026 18:44 | **15 dressings**: Classic French Vinaigrette, Balsamic, Honey Mustard, Caesar, Ranch, Blue Cheese, Thousand Island, Green Goddess, Lemon Herb, Tahini Lemon, Sesame Ginger, Miso, Raspberry Vinaigrette, Greek (red wine & oregano), Avocado Lime | Albert |
| D50 | 8 Dec 2026 18:44 | Each recipe **makes about 250 ml** (dresses about 4 big salads); storage time on each card | Albert |
| D51 | 8 Dec 2026 18:44 | **Caesar on a shop-bought mayonnaise base** (no raw egg) | Albert |
| D52 | 8 Dec 2026 18:59 | Dressing photos (dressings_v1 seed 23) **approved**; cover: **a more colourful dressing** than the French vinaigrette (Greek and raspberry covers drawn to choose from) | Albert |
| D53 | 8 Dec 2026 19:13 | Salad dressings cover **R23** (raspberry vinaigrette on spinach, raspberries and goat's cheese) | Albert |
| D54 | 8 Dec 2026 19:43 | Burger photo look: **an open burger on the gold-rim plate** - bottom bun with the patty and toppings, the top bun leaning beside it | Albert |
| D55 | 8 Dec 2026 19:43 | **15 burger patty creations**: Classic Smash Beef, Bacon Cheeseburger, Blue Cheese Stuffed Beef, Lamb & Feta, Spiced Lamb Kofta, Chicken Pesto, Buffalo Chicken, Turkey & Cranberry, Pork & Apple, Korean BBQ Pork, Salmon & Dill, Thai Prawn, Black Bean & Chipotle, Halloumi & Mushroom, Chickpea Falafel | Albert |
| D56 | 8 Dec 2026 19:43 | Each recipe **makes 4** burgers (patties about 150 g) | Albert |
| D57 | 8 Dec 2026 20:20 | Burgers the model would not draw: card 01 **Classic Cheeseburger** (was Smash), card 12 **Surf & Turf** (Thai-spiced beef with prawns, was Thai Prawn), card 14 **Beef & Halloumi** (was Halloumi & Mushroom), each written to match its photo; cover **K7** (black bean) | Albert |
| D58 | 8 Dec 2026 ~22:00 | Burger card 11 **Mushroom & Swiss** beef (replaces Salmon & Dill: three photo runs drew the salmon raw-looking) | Albert |
| D59 | 8 Dec 2026 ~22:30 | Fried rice photo look: **a smooth dome turned out from a bowl onto the gold-rim plate** (cream background, house angle), garnish on top | Albert |
| D60 | 8 Dec 2026 ~22:30 | **11 fried rice dishes**: Egg Fried Rice, Chicken, Special (char siu pork & prawn), Yangzhou, Thai Pineapple, Thai Basil (Khao Pad Krapow), Nasi Goreng, Kimchi, Japanese Garlic (Yakimeshi), Spicy Sichuan Pork, Vegetable & Tofu (13 slides) | Albert |
| D61 | 8 Dec 2026 ~22:30 | Each recipe **serves 2** (one wok batch) | Albert |
| D62 | 8 Dec 2026 ~23:10 | The 11 fried rice photos (friedrice_v1 seed 23) **approved**; cards written to match them (sliced chicken on 02 and 06, 2 dried chillies each on 10) | Albert |
| D63 | 8 Dec 2026 ~23:10 | Nasi goreng: **runny yolk with British Lion eggs**, whites fully set; the card tells readers with other eggs to cook the yolk firm (two runs would not draw a firm yolk) | Albert |
| D64 | 8 Dec 2026 ~23:10 | Fried rice cover **P23** (special fried rice with char siu and prawns) | Albert |
| D65 | 10 Dec 2026 ~02:30 | Couscous photo look: **a loose, fluffy mound on the gold-rim plate** (cream background, house angle), toppings on top | Albert |
| D66 | 10 Dec 2026 ~02:30 | **11 couscous recipes**: Lemon & Herb, Moroccan Spiced Chicken, Roasted Vegetable & Feta, Jewelled (pomegranate, pistachio, apricot), Harissa Chickpea, Spiced Lamb & Apricot, Garlic Chilli Prawn, Halloumi & Mint, Herby Tomato & Cucumber, Chorizo & Pepper, Pesto & Sun-dried Tomato (13 slides) | Albert |
| D67 | 10 Dec 2026 ~02:30 | Each recipe **serves 4** | Albert |
| D68 | 10 Dec 2026 ~03:10 | The 11 couscous photos (couscous_v1h seed 23) **approved**; cover **R7** (roasted vegetables and feta) | Albert |
| D69 | 10 Dec 2026 ~03:45 | **Giant (pearl) couscous** for every card, to match the approved photos (review r1#1): 250 g simmered in 500 ml stock, covered, on low 8 minutes | Albert |
| D70 | 10 Dec 2026 ~04:00 | Couscous card 06: **diced lamb leg steak** instead of mince (two photo runs would not draw mince); one more photo run | Albert |
| D71 | 10 Dec 2026 ~04:00 | Fried chicken photo look: **golden pieces piled on the gold-rim plate with a small gold-rim bowl of the dip on the plate** | Albert |
| D72 | 10 Dec 2026 ~04:00 | **11 fried chicken recipes with dips**: Southern + Honey Mustard, Korean + Gochujang Mayo, Nashville Hot + Ranch, Buffalo Wings + Blue Cheese, Karaage + Lemon Mayo, Cajun Popcorn + Remoulade, Garlic & Herb + Aioli, Lemon Pepper Tenders + Garlic Yogurt, Parmesan + Marinara, Coconut + Sweet Chilli, Peri-Peri + Lime Crema | Albert |
| D73 | 10 Dec 2026 ~04:00 | **Boneless chicken thigh, deep-fried** (wings only for Buffalo); an air-fryer tip on each card | Albert |
| D74 | 10 Dec 2026 ~04:00 | Each recipe **serves 4** | Albert |
| D75 | 10 Dec 2026 ~05:00 | Fried chicken: boneless kept (two runs drew drumsticks; the third, worded as 'bites', worked); the 11 photos **approved**; cover **K23** (Korean glazed bites) | Albert |
| D76 | 10 Dec 2026 ~06:30 | Fried chicken review r1#1: bone ends show at 2x on cards 01, 02, 03, 05, 07, 10, 11 and the cover, so those cards use **bone-in chicken pieces** (thighs and drumsticks) fried at 160 °C to 75 °C at the bone; 06 (popcorn bites), 08 (strips) and 09 (Parmesan) stay boneless; 04 stays wings | Albert |
| D77 | 10 Dec 2026 ~19:20 | Cheesecake photo look: **one neat slice on the gold-rim plate** showing its layers, small topping; the cover shows a **whole uncut cheesecake** | Albert |
| D78 | 10 Dec 2026 ~19:20 | **9 cheesecake styles**: New York, Basque Burnt, Japanese Soufflé, Italian Ricotta, No-Bake Vanilla Berry, Chocolate, Speculoos (Biscoff-style) No-Bake, Salted Caramel, Lemon Swirl (11 slides) | Albert |
| D79 | 10 Dec 2026 ~19:20 | Each recipe: **20 cm (8 in) springform tin, serves 10** | Albert |
| D80 | 10 Dec 2026 ~21:30 | Cheesecake photos approved: 01 s23, 04 s7, 05 s51, 06 s51, 07 r3, 08 s51, 09 s51; cover **New York s23**. Basque (02) and Japanese (03) drew a biscuit base in both runs: **edit the base out** of the r3 photos (Qwen edit) | Albert |

## Defaults chosen by Claude, not yet confirmed by Albert

These were picked to get going; confirm or change when he says so.

- Slide size 1080 x 1440 (3:4): Instagram's native portrait and the exact profile-grid tile.
- UK spelling (flavour, moulds); temperatures in °C with °F. (Grams only was replaced by D14: UK + US side by side.)
- 10 variations per post, all different, each with its own garnish; 12 slides (cover, 10 cards, closing).
- Every recipe card includes its sauce and garnish quantities (the reference post left them out).
- Closing slide: "Which one will you make first?", grid of all ten, save / share / follow.
- Instagram AI label switched on for every post (required for photorealistic AI images from 2 Dec 2026).
- (7 Dec 2026, proposed) A reviewer's own MINOR fix applied word for word, with tests and precheck PASS, needs no
  extra confirmation round (used once: round 5's raspberry amount, 180 g -> 220 g). Any other change after a PASS
  gets a confirmation review (E110).
