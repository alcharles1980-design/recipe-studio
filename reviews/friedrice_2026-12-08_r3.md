# Independent review: friedrice (2026-12-08, round 3)
Verdict: PASS
Checked: 13 slides, 11 cards, 91 ingredient lines, 22 US conversions spot-checked

Precheck: `slides/friedrice/precheck.json` verdict PASS, 0 fails, 0 warnings. Its content_sha256 (36388ef3...353d309b)
equals the sha256 of `content/friedrice.json`, and its caption_sha256 (2a8409a0...c7a66b) equals the sha256 of
`content/friedrice_caption.json`. `python -m pytest -q tests/`: 153 passed. `tools/photo_check.py post`: 1 candidate
(card 04, 933,585). It is a shadow between rice grains, not a speck. Garnish crops at 2x: card 03 has 3 prawns (step 5 says
"3 of the prawns"; one tail is visible, accepted); card 05 has 3 cashews and 2 coriander sprigs; card 10 has 2 dried
chillies (the tip says 2 each) and a heap of peppercorns (accepted, D62); card 06 has 2 chilli rings and 3 crispy basil
leaves; card 07 has 1 fried egg with crispy shallots on the yolk.

| # | Severity | Error id | Slide / card | Field | Problem | Suggested fix |
|---|---|---|---|---|---|---|
| 1 | MINOR | NEW | 12 / card 11 Veg & Tofu | step 1 vs tip 2 | Step 1 fries the tofu "8 minutes" and never says to turn it. Tip 2 says "leave it alone so it browns". A cook following both gets cubes browned on one face only, but the tagline ("Crisp golden tofu") and the photo show cubes golden on every side. | Tip 2: "Fry the tofu in one layer; leave it 2 minutes between turns so it browns." Or step 1: "...on medium-high 8 minutes, turning." |
| 2 | MINOR | E12 | 12 / card 11 Veg & Tofu | step 1 | "fry in half the oil", on the only card that lists two oils (vegetable oil and toasted sesame oil). Step 2 says "the rest of the vegetable oil", so the cook can work it out, but step 1 is ambiguous. | "fry in half the vegetable oil in a wok on medium-high 8 minutes." |
| 3 | MINOR | E108 | caption hook, cover badge; 03 / card 02 tip 3; 06 / card 05 tip 2 | "one wok" vs tips | The hook says "all in one wok" and the cover badge says "One wok". But card 02 toasts the sesame seeds "in a dry pan" and card 05 toasts the cashews "in a dry pan", which is a second pan. | "Toast the sesame seeds in the dry wok 1 minute, until golden, before you start." Do the same for the cashews (3 minutes). |
| 4 | MINOR | E150 | cards 02, 03, 06, 07, 11 | list order | The lists do not follow the order of use. The ingredient each method fries first sits under "Add-ins & garnish": chicken on 02 and 07, prawns on 03, tofu and cornflour on 11. On 06 the basil, fried in step 1, comes last. The same role is also filed two ways: chicken thigh is a base line on 06 but an add-in on 07. | Either move each first-fried protein to the top of the base list (after the rice), or record in DECISIONS / rule 2.2 that fried rice uses a fixed "rice base, then add-ins" pattern. |
| 5 | MINOR | E50 | 08 / card 07 Nasi Goreng | step 4 | "Using a small bowl, mould the rice into domes on 2 plates" is the same action that the other 10 cards and caption tip 4 word as "Pack half into a bowl, turn out onto one of 2 plates; repeat". | "Pack half into a small bowl, turn out onto a plate; repeat; wipe the wok." (if it fits) or accept. |
| 6 | MINOR | NEW | caption | allergen line, soy | Every allergen group lists its dishes in card order except soy: "...Sichuan Pork, Veg & Tofu, Thai Basil, Nasi Goreng, Kimchi". The content is correct. | "soy (Egg Fried Rice, Chicken, Special, Thai Pineapple, Thai Basil, Nasi Goreng, Kimchi, Garlic, Sichuan Pork, Veg & Tofu)". |
| 7 | MINOR | E113 | dishes/friedrice.md | Food safety, leftovers | The brief still says "chill leftovers within 1 hour, never reheat them again". It does not have the "eat them cold within 24 hours" that this round added to caption tip 3. The brief is now out of step with the caption. | "Leftovers: ... chill within 1 hour, eat cold within 24 hours, never reheat them again (caption tip, E191)." |

## Follow-up (round 2, reviews/friedrice_2026-12-08_r2.md)
| R2 # | Status | Evidence |
|---|---|---|
| 1 (E191 leftovers keep-time) | FIXED | Caption tip 3: "...chill any leftovers within 1 hour, eat them cold within 24 hours and don't reheat them again." It matches FSS. The brief has not been updated: finding #7. |
| 2 (E161 card 11 heat / wok) | FIXED | Step 1 "in a wok on medium-high 8 minutes"; step 2 "Lift out the golden tofu"; step 3 "Turn the heat to high". New nits on the same step: #1, #2. |
| 3 (E161 card 06 oil not heated) | FIXED | Step 1: "Heat the vegetable oil in a wok until it shimmers; fry the basil 20 seconds until crisp; lift out." |
| 4 (garlic 5 min on high, now E194) | FIXED | Step 2: "...5 minutes, until no pink is left; add the garlic for the last minute." Other cards add garlic with vegetables for 2 minutes (02, 05, 07, 11), which E194's prevent rule allows. |
| 5 (E12 nasi goreng shallots) | FIXED | Step 5: "...top with them and the crispy shallots." |
| 6 (firm-yolk cue) | FIXED | Tip 3: "Runny yolk: British Lion eggs only. Other eggs: lid on 2 more minutes, yolk firm." |
| 7 (E13 prawn line) | FIXED | Line "Peeled king prawns, raw" (150 g = peeled weight). Tip 2 "Leave the tails on the peeled prawns (shrimp)" gives the US name once (E149) and the tails. One tail is visible in the photo (accepted). |
| 8 (E15 egg size) | FIXED | "Large eggs, beaten" on 01-04; "Large eggs, British Lion" on 07. |
| 9 (E135 sesame oil 5 g -> 1 tsp) | ACCEPTED | As listed in the brief: 5 g / 4.5 g per tsp = 1.11 tsp (-10%, a 0.5 g difference). Cards 01, 08, 11. |
| 10 (E103 alt text pick 8) | FIXED | Pick 8 now reads "...with a fried egg and crispy shallots on top. Recipe card." (90 characters). |

## US conversions spot-checked (my own arithmetic, densities from tools/us_measures.py)
| Line | Sum | Card | Off by | Result |
|---|---|---|---|---|
| Rice | 400 / 158 = 2.53 cup | 2½ | -1% | ✓ |
| Vegetable oil | 28 / 4.5 = 6.2 tsp | 2 tbsp | -3% | ✓ |
| Vegetable oil | 42 / 4.5 = 9.3 tsp | 3 tbsp | -4% | ✓ |
| Soy | 20 / 5.3 = 3.77 tsp | 3.75 | ✓ | ✓ |
| Soy | 30 / 5.3 = 5.66 tsp | 2 tbsp | +6% | ✓ |
| Soy | 15 / 5.3 = 2.83 tsp | 2¾ | -3% | ✓ |
| Peas | 60 / 134 = 0.448 cup | ¼ cup + 3 tbsp (0.4375) | -2% | ✓ |
| Ham | 120 / 140 = 0.857 cup | ⅔ cup + 3 tbsp (0.854) | ✓ | ✓ |
| Salt | 3 / 6 | ½ tsp | ✓ | ✓ |
| Cashews | 40 / 137 = 0.292 cup | ¼ cup + 2 tsp (0.292) | ✓ | ✓ |
| Curry powder | 4 / 2.0 | 2 tsp | ✓ | ✓ |
| Basil | 10 / 24 = 0.417 cup | ¼ cup + 3 tbsp (0.4375) | +5% | ✓ |
| Kecap manis | 30 / 6.7 = 4.48 tsp | 1½ tbsp | ✓ | ✓ |
| Sambal | 10 / 5 | 2 tsp | ✓ | ✓ |
| Gochujang | 15 / 6.3 = 2.38 tsp | 2½ | +5% | ✓ |
| Kimchi juice | 30 / 5 = 6 tsp | 2 tbsp | ✓ | ✓ |
| Kimchi | 150 / 150 | 1 cup | ✓ | ✓ |
| Chilli oil | 30 / 4.0 = 7.5 tsp | 2½ tbsp | ✓ | ✓ |
| Butter | 20 / 14.2 = 1.41 tbsp | 1½ | +6% | ✓ |
| Cornflour | 10 / 7.0 = 1.43 tbsp | 1½ | +5% | ✓ |
| Peas and carrots | 100 / 134 = 0.746 cup | ¾ | ✓ | ✓ |
| Weights | 250 g = 8.82 oz -> 8¾; 120 g = 4.23 -> 4¼; 150 g = 5.29 -> 5¼; 200 g = 7.05 -> 7 | | | ✓ |

Only toasted sesame oil (-10%, accepted) is outside 8%.

## What I checked and found correct
- **A. Slides against the content file.** I read all 13 slides line by line against the content file. All 91 lines, their UK and US amounts, 55 steps and 33 tips match. Nothing is cut off or overlapping.
  - Each card's number, title, tagline and photo belong together.
  - Cover: 11 / Fried Rice Dishes / Made Easy / Recipe Cards / Easy, One wok / 15–30 min, With cooked rice / 11 Recipes / swipe cue / handle.
  - Closing grid: 01-11 in order with the caption's short names, plus save, share, follow and the handle.
- **B. Recipe completeness.** Every listed ingredient is used and every used ingredient is listed. Each garnish is listed and visible in its photo (02 and 06 chicken on top, 09 specks: accepted under D62).
  - Every card has 5 steps, with a time and a heat level or cue for every heating step.
  - The deliberate changes read correctly: 06 shimmering oil and garlic for the last minute; 11 medium-high tofu, then high heat; 07 eggs plus crispy shallots and the lid cue; 03 peeled prawns line and tip.
  - No tip contradicts a step, apart from the tofu nit (#1).
- **C. Quantities and conversions.** Rice is 200 g cooked a person (brief 180-250 g). Oil is 28 g, or 42 g with a split given (07, 11). Eggs 2-3; soy 15-30 g; Yangzhou uses salt only.
  - 22 conversions were checked: all within 6%, except the accepted sesame oil.
  - No gram figure appears in any step or tip. 1.5 cm carries (½ in).
- **D. Food safety.** Every card ends "steaming hot all through" (E189). Chicken and pork reach "no pink left" and prawns "pink and opaque". Scrambled eggs cook until no liquid egg is left.
  - Nasi goreng follows D63: Lion eggs, whites fully set, a firm-yolk cue for other eggs.
  - Rice: cooled within 1 h and used within 24 h (card 01, caption tip 1). Leftovers: within 1 h, cold within 24 h, no second reheat (caption tip 3).
  - Ready-to-eat beansprouts; frozen veg is stir-fried hot; the kimchi label tip is there; basil is dried before frying.
  - No gelatin, enzyme fruit or alcohol.
- **E. Consistency and house rules.** The same ingredient has the same name on every card (Light soy sauce, Toasted sesame oil, Large eggs, Frozen peas, Spring onions). Spelling is UK. The 11 flavours, garnishes and taglines are all different.
  - Every photo is a dome on the gold-rim plate on cream (D59).
  - The cover (D64) shows the whole dish, with no spoon, no bite and nothing extra in the frame.
- **F. Caption pack.**
  - Hook: names the dish, under 125 characters; see #3 for "one wok".
  - Caption tips 1-4 agree with the cards. No health, diet or "foolproof" claims.
  - Allergen line: checked against all 91 lines. It is complete, with nothing extra.
    - milk 09; cashew 05; egg 01-04, 07; gluten everywhere except 04; fish 05, 06; crustaceans 03; molluscs 03, 06; sesame 01, 02, 08, 11; soy everywhere except 04.
    - Label notes: shallots, char siu, kimchi, chilli oil, curry powder.
    - The soy group is out of card order: #6.
  - Hashtags: 5, lower case. The flavour list matches the grid.
  - Alt text: 13 lines of 84-97 characters; each matches its photo at 2x.
  - POSTING.md: the AI label step is there, and the pick-by-number order works for posting by hand.
