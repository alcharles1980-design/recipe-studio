# Independent review: spaghetti (2026-12-07, round 2)
Verdict: PASS
Checked: 12 slides, 10 cards, 72 ingredient lines, 37 US conversions spot-checked (all 32 distinct list amounts, which cover every one of the 72 lines, plus the 5 amounts in steps, by my own arithmetic at the densities in tools/us_measures.py)
Findings: 0 BLOCKER, 0 MAJOR, 15 MINOR

Standout:
- **Round 1's three MAJORs are gone.** The puttanesca olives now add up: 100 g (¾ cup) is about 20-23 pitted olives, so
  12 go on top and about 10 go into the sauce. The bolognese and cacio e pepe photos read correctly at phone size.
  **I do not rate either photo MAJOR now.** At 2x both still fail, though. The bolognese mince is glossy round beads in a
  lacquered red sauce. The cacio e pepe pepper is still round, poppy-seed-like black dots, the pecorino looks like rice
  grains, and the strands show no creamy coat. After four attempts each, ask Albert to accept them (#1, #2).
- **The cooking minors most worth fixing (text only, all cheap):**
  - The bolognese and arrabbiata sauces are never seasoned. The round-1 fix removed card 02's only salt line (#3).
  - Cacio e pepe never says to add more pasta water if the sauce tightens (#4).
  - On aglio e olio, step 3 uses all the chilli but step 5 tops the bowls with "a pinch of chilli flakes", and the toss
    is never put back on the heat (#5, #6).
  - The mushroom card does not say how to split the butter between the 2 batches (#7).
- **The gate is clean.**
  - precheck.json says PASS with 0 fails and 0 warnings.
  - Its content_sha256 (0c37fd56...e6b2b) equals sha256(content/spaghetti.json). Its caption_sha256 (6d661d3b...cbb5)
    equals sha256(content/spaghetti_caption.json).
  - validate.py: 0 FAIL, 0 WARN. caption.py check: 0 FAIL, 0 WARN (caption 1,331 characters, hook 76).
  - caption.txt, alt_text.txt and POSTING.md are byte-identical to what tools/caption.py builds now. I compared them in
    memory and wrote nothing.
  - photo_check post (which rewrote slides/spaghetti/speck_candidates.jpg, as the brief requires) gave 8 candidates.
    Seven are shadow gaps between strands. 06 (923,456) is the one faint flecks of round 1 left after the despeckle: 2-3
    px, visible only at 6x.
- **Follow-up of round 1's 34 findings:** 21 FIXED, 10 PARTLY, 0 NOT FIXED, 3 ACCEPTED.
- The stop rule (7_review 7.2) lets this post go as reviewed. I recommend fixing the text minors #3-#8 and #12 first,
  because a cook will meet them, and then running a confirmation round (E110).

| # | Severity | Error id | Slide / card | Field | Problem | Suggested fix |
|---|---|---|---|---|---|---|
| 1 | MINOR | E61, E132, E115 | slide 08 / card 07 Cacio e Pepe | Photo, alt text | **Not MAJOR:** at phone size (slide shrunk to 420 px wide), it reads as pasta with black pepper and grated cheese. At 2x, v6 s3 still has round 1's faults. The pepper is round, evenly spread black dots (finer than before, but still poppy-seed-like, not angular flakes). The pecorino mound is short, thick grains that read as cooked rice or grated mozzarella. The strands are plain and dull, with no creamy coat, so the "creamy pecorino" of the tagline and alt text ("peppery and creamy") is not shown. SOURCES.md calls this pick a "fine grey pepper dusting". It is not grey and not a dusting. This is the fourth attempt (v3-v6), and E61 says to stop retaking after two failed tries and change the words or ask. | Add "accept the cacio e pepe pepper and cheese look (fine at phone size, poppy-seed dots and rice-like cheese at 2x)?" to HANDOVER 2a (E115) and record Albert's answer as a D-row. Correct the SOURCES.md note to "black round pepper dots, rice-like pecorino; accepted at phone size". Alt text: "Spaghetti cacio e pepe flecked with black pepper, topped with grated pecorino. Recipe card." (91). |
| 2 | MINOR | E61, E115 | slide 03 / card 02 Bolognese | Photo | **Not MAJOR:** at phone size, v6 s1 reads as spaghetti in a meat ragù, which fixes round 1's MAJOR. The parmesan is now 4 thin flat shavings, which matches tip 2 (peeler). At 2x, the mince is still glossy, rounded red beads of one size in a lacquered, bright red sauce (cooked ragù is red-brown and matte-glossy). The strands look varnished. It is the third look of "beads" (v3, v5, v6). | Accept at phone size, and record it in HANDOVER 2a with #1. Add "minced beef: glossy beads three times (v3, v5, v6)" to 5_imagery 5.5a (#14). |
| 3 | MINOR | NEW, E111 | slides 03, 04 / cards 02 Bolognese, 03 Arrabbiata | Steps / tips | Neither sauce is ever salted. Cards 01 (tip 2), 04 (tip 1) and 10 (tip 2) say when to add a pinch of the salt. Card 02 cooks 500 g mince, milk and 400 g tomatoes for 45 minutes, and card 03 cooks 800 g tomatoes, both without a word on seasoning, so a cook who follows the card exactly serves a flat sauce. Round 1 #27 removed card 02's salt tip because it repeated card 01's wording, and that also removed the card's only seasoning instruction (E111: a fix drops a needed line). | Card 02 step 3: "Add the milk and simmer until almost gone, then the tomatoes; simmer gently 45 minutes; season to taste." (about 104). Card 03 step 2: "Add the tomatoes, crushed by hand; simmer 15 minutes, until thick; season to taste." (about 84). |
| 4 | MINOR | NEW | slide 08 / card 07 Cacio e Pepe | Step 4 | The card keeps 250 ml and uses 120 ml in step 3. Step 4 then tosses in about 110 g of pecorino "until creamy" and never says to add more pasta water. A cacio e pepe sauce often tightens or clumps as the cheese goes in. The remaining 130 ml is what rescues it, but only this card leaves the cook without that cue (the others say "adding pasta water until glossy"). | "Off the heat, wait 1 minute; toss in most of the pecorino a handful at a time, with pasta water, until creamy." (110) |
| 5 | MINOR | E10, E46 | slide 10 / card 09 Aglio e Olio | Steps 3 and 5 | Step 3 says "add the chilli" (the whole 1 g line). Step 5 then tops each bowl with "a pinch of chilli flakes": 4 pinches, roughly a third to a half of the line, which the method has already used. Card 05 handles the same thing well ("most of the pepper" ... "the rest of the pepper"). | Step 3: "Off the heat, lift out some garlic; add most of the chilli, then 120 ml (½ cup) pasta water (it spits)." (103). Step 5: "Divide between 4 bowls; top each with the crisp garlic and the rest of the chilli." (82). |
| 6 | MINOR | NEW, E41 | slide 10 / card 09 Aglio e Olio | Step 4 | Step 3 takes the pan off the heat. Step 4, "Toss the spaghetti in the pan for 1–2 minutes, until the sauce turns cloudy and clings", never puts it back. Aglio e olio is emulsified by tossing over heat: the 120 ml of water has to reduce into the oil. Off the heat, the oil and water can stay thin and separate, so the step's own cue may never come. | "Toss the spaghetti in the pan over a medium heat for 1–2 minutes, until the sauce turns cloudy and clings." (106) |
| 7 | MINOR | NEW | slide 11 / card 10 Creamy Mushroom | Steps 1-2 | "Fry the mushrooms in the butter in 2 batches" does not say how to split the 30 g of butter. That was round 1 #25's second point, and a cook may put all of it in with the first batch. Step 2 then adds garlic, thyme and cream to the pan without first returning the first batch (less the quarter kept back). | Step 1: "Fry the mushrooms in 2 batches, half the butter each, 5 minutes a batch, until golden; keep a quarter back." (107). Step 2: "Return the rest; add the garlic and thyme leaves for 1 minute, then the cream; simmer 3 minutes." (about 95). |
| 8 | MINOR | E149 | slide 03 / card 02 Bolognese | Ingredient name | "Beef mince" is the UK name. US cooks say ground beef, and "mince" can suggest mincemeat. Rule 2.2 / E149 asks for the US name once, as card 10 now does for chestnut (cremini). ("Dried chilli flakes" is usually "red pepper flakes" in the US but is clear enough.) | "Beef mince (ground beef)": 24 characters, which fits the limit. |
| 9 | MINOR | E61, E63, E66, E56 | slide 10 / card 09 Aglio e Olio | Photo | The v5 s2 garlic on top is no longer almond-like (round 1 #22), but at 2x it is 4 round, lacy, pitted discs with dark brown rims, each about a quarter of the nest's width. Slices of a garlic clove are small ovals. These read as crackers or parmesan crisps (frico), which suggests a cheese the recipe does not have (E66). The brown rims go against tip 1, "golden, not brown". At phone size they pass as golden crisps. | Accept at phone size (and list it with #1). If retaking anyway: "four or five small, thin, oval slices of fried garlic, each about the size of a fingernail, pale golden and translucent". |
| 10 | MINOR | E65, E61 | slide 06 / card 05 Carbonara | Photo (unchanged since round 1) | The wording half of round 1 #13 is fixed ("keep a quarter back"). The photo is unchanged. It has about 8 large cubes on one bowl, while a quarter of 120 g raw guanciale is about 4-5 g of crisp cubes a bowl; by eye the pile is 2-3 times that. At 2x the cubes look candied, the pepper on them is round poppy-seed dots, and the strands show no silky egg coat. At phone size it reads as carbonara. | Accept at phone size (HANDOVER 2a, with #1), or retake with "four or five small, crisp, golden-brown fried guanciale pieces, matte with browned edges, coarsely cracked black pepper". |
| 11 | MINOR | E61, E145, E65 | slide 05 / card 04 Puttanesca | Photo (unchanged since round 1) | The tip half of round 1 #14 is fixed. At 2x the capers are still smooth round green balls that read as peas. The sauce has sharp-edged red cubes, like raw tomato or red pepper, for tinned tomatoes crushed and simmered 15 minutes, which is the look E145 (filed after round 1) rules out. Besides the 3 olives on top, the bowl shows about 5 more whole olives: about 8 a bowl, where 100 g gives about 5. At phone size it reads as puttanesca. | Accept at phone size with the others (HANDOVER 2a). If retaking: "small, wrinkled, olive-green caper buds" and "a soft, broken-down, simmered tomato sauce". |
| 12 | MINOR | E106 | slide 01 / cover; caption pack | Time badge, cover alt text | The badge says "15–30 min", but every card boils 4 litres of water (about 10 minutes) and cooks dried spaghetti (9-11 minutes), so no card is on the table in 15 minutes from cold. The quickest (aglio e olio, alfredo, carbonara) take about 20-25 minutes. Round 1 #21 asked for the badge to be checked; the tagline and hook were changed, the badge was not. Rule 3.6 makes the badge's first line hands-on time, but its second line ("Bolognese 1¼ h") is total time, so readers will take both as total. | Badge "20–30 min". Cover alt text: "Cover: 10 Spaghetti Sauces, easy, 20–30 min (bolognese 1¼ h). Spaghetti marinara with basil." (92). |
| 13 | MINOR | E113, E147 | dishes/spaghetti.md; assets/spaghetti/SOURCES.md | Flavour table, text | The dish brief is still out of step with the cards in places (round 1 #33). Flavour table: 05 "cracked pepper" (card: "Black pepper, ground"); 07 "grated pecorino and coarse pepper" (the card no longer puts pepper on top); 08 "a basil leaf" (card: basil sprigs). Line 8 still writes "4 l (4 qt)", line 32 "3 l (3 qt)" and line 38 "in 4 l", which are the forms E147 retired. SOURCES.md describes the cacio pick as a "fine grey pepper dusting" (see #1). | Update those three rows and write "litres" in full. Correct the SOURCES.md note in the same commit as any card change. |
| 14 | MINOR | E01, E143 | skill/references/5_imagery.md 5.5a | Garnish render list | The pasta block records the v1-v4 results only. Round 1 #34's request ("each garnish's result, and the wording that worked") is half done. Missing: the pine nut wording that worked on v5 s2 ("small, slender and teardrop-shaped, lightly golden-brown on their edges"), the garlic chips (v5: oversized lacy discs, #9), the ragù (beads a third time, v6, #2), and cacio pepper ("finely ground grey-black ... soft dusting" still gave round dots, v6, #1). The table itself says "Add every new garnish tried to this table with its result." | Add the four results to 5.5a (pine nuts under "renders well"; the other three under "avoid"). |
| 15 | MINOR | E115, E113 | HANDOVER.md | Status row, 2a open questions | The spaghetti status row still says "independent review round 1 next". Section 2a has no spaghetti question, although round 1 and this round both leave items for Albert. These are the cover pick (s51 provisional) and the photo looks accepted at phone size (marinara raw cubes r1 #5, arrabbiata chilli cubes r1 #8, and this round's #1, #2, #9, #10, #11). | Update the status row and add a question 7, "Spaghetti: pick the cover; accept these photo looks at phone size?". Record his answers as D-rows. |

## Follow-up of round 1 (reviews/spaghetti_2026-12-07.md)
(git was not run, as briefed. Evidence is from the current content file, slides, photos and docs, set against round 1's text.)

| r1 # | r1 severity | Status | Evidence |
|---|---|---|---|
| 1 | MAJOR | PARTLY | Bolognese is now v6 s1 and reads as a meat ragù at phone size, so it is no longer MAJOR. At 2x the mince is still glossy beads (this round #2). |
| 2 | MAJOR | PARTLY | Cacio is now v6 s3 and reads as cacio e pepe at phone size, so it is no longer MAJOR. At 2x the pepper is still round dots, the cheese looks like rice and the strands are not creamy (this round #1). |
| 3 | MAJOR | FIXED | "Black olives, pitted 100 g ¾ cup" (100/135 g per cup = 0.74 cup). Step 2 says "(keep 12 olives and a few capers back)". At about 4.4-5 g a pitted olive, that is 20-23 olives: 12 on top, about 10 in the sauce. The brief's line 29 matches. |
| 4 | MINOR | FIXED | Step 5: "top each with a small basil sprig". Tip 3: "Add the basil just before serving so it stays bright green." The photo has one sprig. |
| 5 | MINOR | ACCEPTED | The marinara and cover photos are unchanged (raw-looking cubes, black flecks on the cover). E145 is filed. Not yet in HANDOVER 2a (this round #15). |
| 6 | MINOR | FIXED | v6 shows 4 thin, flat shavings and no curls. Tip 2: "Shave the parmesan with a vegetable peeler for thin, flat shavings." |
| 7 | MINOR | FIXED | Tip 1: "...as in Marcella Hazan's ragù." The brief credits Hazan (line 27) and E146 is filed. |
| 8 | MINOR | ACCEPTED | The arrabbiata photo is unchanged (chilli flakes drawn as cubes). It is fine at phone size. |
| 9 | MINOR | FIXED | Cards 01, 03 and 04 and card 09 step 2 all say "over a low heat for 4–5 minutes" (04: "until the anchovies melt"; the others: "pale gold"). |
| 10 | MINOR | FIXED | No range is split on any slide: "4–5 minutes" (01, 03, 04, 09), "2–3 minutes" (08) and "1–2 minutes" (09) each stay on one line. |
| 11 | MINOR | FIXED | All 10 pasta steps say "4 litres (4 qt)", and card 07 says "3 litres (3 qt)". validate.py has the E147 WARN (line 163). The dish brief still has "4 l" (this round #13). |
| 12 | MINOR | PARTLY | Done: "Spaghetti (dried)" on all 10 cards, "Large eggs, pasteurised", "Pecorino Romano, grated" on 05, 07 and 08. Still missing: the size on "Egg yolks, pasteurised". At 3 yolks that is negligible, so I accept it. |
| 13 | MINOR | PARTLY | Wording fixed: step 1 says "keep a quarter back", step 5 "the kept-back guanciale". The photo is unchanged: oversized pile, candied look, poppy-seed pepper (this round #10). |
| 14 | MINOR | PARTLY | Tip 2 now reads "Any pitted black olives work, in the sauce and on top; Kalamata are tastiest." The capers in the photo still read as peas (this round #11). |
| 15 | MINOR | FIXED | The method is rewritten. Step 1 toasts the pepper "over a medium heat for 1 minute". The pasta goes straight into the pan with 120 ml of pasta water, with no wait for cooled water. Step 4 has a time ("wait 1 minute"). A new gap: the cue for more pasta water (this round #4). |
| 16 | MINOR | FIXED | The steps say "pasta water". Tip 3: "Cooking in just 3 litres makes starchier water and a creamier sauce." |
| 17 | MINOR | FIXED | Every toss step now says "pasta water" ("a splash of pasta water" on 02, 06 and 10; "some pasta water" on 08). |
| 18 | MINOR | FIXED | The tagline is "Fresh basil, pine nuts and cheese in a no-cook sauce." (53). The 30 g of pine nuts in the sauce are used raw, so the claim is true. |
| 19 | MINOR | FIXED | v5 s2 shows slender, pointed, golden pine nuts. There are about 40 on the bowl (about 8 g, against the 5 g a bowl the list gives): slightly generous, accepted. |
| 20 | MINOR | FIXED | "Fresh basil" on cards 01 and 08. Card 08 keeps back "4 small basil sprigs", and its photo shows a sprig. |
| 21 | MINOR | PARTLY | The tagline is "...a speedy classic." and the hook is "From a speedy aglio e olio to a slow Sunday bolognese." The cover badge still says "15–30 min" (this round #12). |
| 22 | MINOR | PARTLY | Retaken (v5 s2): no longer almond-like. The new chips are oversized lacy discs with brown rims (this round #9). |
| 23 | MINOR | FIXED | Step 3: "Off the heat, ... then 120 ml (½ cup) pasta water (it spits)." E148 is in 4_method 4.3. |
| 24 | MINOR | FIXED | Step 5: "2 small thyme sprigs". Step 1: "keep a quarter back". The photo has 2 sprigs and about 9-10 slices, which is about a quarter of 400 g. |
| 25 | MINOR | PARTLY | Fixed: 2 batches of 5 minutes each, with the heat in tip 1 ("Medium-high heat..."), so the step and tip no longer contradict each other. Still missing: how to split the butter, and returning the first batch (this round #7). |
| 26 | MINOR | FIXED | Tip 3: "Chestnut (cremini) mushrooms beat white ones, in the sauce and on top." E149 is in 2_ingredients 2.2. |
| 27 | MINOR | FIXED | Card 02's salt tip is replaced (tip 2: peeler). This also left the bolognese with no seasoning at all (this round #3). |
| 28 | MINOR | FIXED | 04: oil, garlic, anchovies, tomatoes, olives, capers. 07: pepper, butter, pecorino. 08: garlic, pine nuts, basil, oil, parmesan, pecorino. All 10 lists are now in order of use. |
| 29 | MINOR | FIXED | Despeckled (RETOUCH.json box 560,200-1240,660, 5,234 px). One 2-3 px fleck is left at (923,456), visible only at 6x. |
| 30 | MINOR | ACCEPTED | 1 g chilli flakes is still "½ tsp" (−10%). |
| 31 | MINOR | FIXED | The cover alt text is "Cover: 10 Spaghetti Sauces, easy, 15–30 min (bolognese 1¼ h). Spaghetti marinara with basil." (92). Change it with #12. |
| 32 | MINOR | FIXED | Caption tip 2 now names "(carbonara, alfredo, cacio e pepe, pesto, mushroom)". All five add their eggs or cheese off the heat. |
| 33 | MINOR | PARTLY | Fixed: arrabbiata 3 g, "ground black pepper 3 g" in the formula table, Hazan credit, olives 100 g. Still missing: flavour-table rows 05, 07 and 08 and "4 l" / "3 l" (this round #13). |
| 34 | MINOR | PARTLY | Fixed: E143 and E144 are now in 7_review 7.2a; 5.5a has a pasta block; E145-E150 are in their reference files. Still missing: the v5/v6 results in 5.5a (this round #14). |

## What I checked and found correct
- **A. Slide text vs content file:** I read all 12 slides line by line against content/spaghetti.json and found every
  line present and unchanged: 72 ingredient lines (UK and US), 50 steps and 30 tips. Nothing is cut off or overlapping
  (two steps end with a one-word line, "sprig." and "basil.", which is fine). Card numbers, titles, taglines and photos
  belong together. The cover has 10, SPAGHETTI, Sauces, Recipe Cards, the subtitle, the Easy / 15–30 min (Bolognese 1¼ h)
  / 10 Recipes badges, the swipe cue and the handle. The closing slide has all ten short names in card order, no clipped
  tile, the save, share and follow lines and the handle.
- **B. Completeness:** Every list line is used, and every ingredient used is listed; validate.py agrees, apart from the
  aglio chilli pinch (#5). Every card has 5 steps and 3 tips, serves 4 and divides into 4 bowls.
  - Each photo's garnish matches its line: 4 chilli rings (03), 3 olives on top (04), 2 thyme sprigs (10), one basil
    sprig (01, 08), flat shavings (02), parsley (06).
  - Kept-back parts are taken out before they change: olives, capers, guanciale, mushrooms, garlic, basil.
  - Pasta water adds up: 120 of 250 ml on 07 and 09.
  - Every heating step has a heat level or cue and a time.
  - Basil appears on 01 and 08, but 08 pairs it with pine nuts and the photos look nothing alike, so it is not a repeat.
- **C. Quantities and conversions:**
  - Every card uses 100 g of dry pasta a person. Sauce lists run 20-265 g a person, inside the brief's 20-300 g. Salt
    is 18 g in 4 litres, or 10 g where deliberate (05 in 4 litres, 07 in 3 litres).
  - My own arithmetic agrees with every US amount within 6%, except the accepted 1 g chilli (−10%). Examples: oil 40 g
    = 3 tbsp (+1%), 70 g = ⅓ cup (+3%), 80 g = ¼ cup + 2 tbsp (+1%); tomatoes 800 g = 3⅓ cups, 400 g = 1⅔ cups; salt
    18 g = 1 tbsp, 10 g = 1¾ tsp (+5%); pepper 3 g = 1¼ tsp (−4%), 4 g = 1¾ tsp; chilli 3 g = 1¾ tsp (+5%); thyme 2 g
    = 2½ tsp; basil 50 g = 2 cups (−4%); pine nuts 30 g = 3½ tbsp (−2%), 20 g = 2½ tbsp (+5.5%); pecorino 120 g =
    1¼ cups (+4%); olives 100 g = ¾ cup (+1%); capers 25 g = 3 tbsp (+2%); butter 60 g = ¼ cup and 30 g = 2 tbsp
    (−5%); cream 250 g = 1 cup (−5%), 180 g = ¾ cup; milk 120 g = ½ cup (+2%); mushrooms 400 g = 5¾ cups; mince 500 g =
    1 lb 2 oz; guanciale 120 g = 4¼ oz; spaghetti 400 g = 14 oz.
  - In the steps: 250 ml = 1 cup, 120 ml = ½ cup, 4 litres = 4 qt (4.23), 3 litres = 3 qt, and 20 g pine nuts = 2½ tbsp
    as in the list.
- **D. Food safety:**
  - The carbonara eggs are pasteurised. That is named in both lines, explained in tip 1, repeated in the caption, and
    the egg goes in off the heat.
  - The mince is browned "with no pink left", then simmered 45 minutes. The make-ahead tip says where it waits (fridge).
  - Water into hot oil is warned ("off the heat ... (it spits)"). The garlic oil and pesto are served at once.
  - There is no alcohol, gelatin, enzyme fruit or raw egg anywhere.
- **E. Consistency and house rules:**
  - UK spelling throughout. Ten different sauces with ten different taglines (41-55 characters).
  - Olive oil (extra virgin), Fresh basil, Pecorino Romano, Parmesan (finely grated / shaved), Heavy cream (35%),
    Butter, Fine salt and Spaghetti (dried) have the same name on every card.
  - All lists are in order of use, and the pasta step is word for word on every card.
  - Every photo has the house style: ivory gold-rimmed pasta bowl, cream seamless background, the same angle and light,
    and no spoon, hand or stray object. The cover is the whole dish with no fork and no bite.
- **F. Caption pack:**
  - The hook names the dish (76 characters) and the flavour list matches the slides in name and order.
  - Tips 1, 2 and 4 agree with the cards. Tip 3 is general advice consistent with cards 04, 05 and 07.
  - The allergen line is exact against every list line: milk on 02 and 05-08 and 10, pine nuts on 08, eggs on 05,
    gluten on all, fish on 04, rennet / not vegetarian on 02, 05-08 and 10, and no alcohol or caffeine.
  - 5 lower-case hashtags.
  - The alt text has 12 lines of 79-98 characters, each true to its photo (counts: 4 chilli slices), apart from
    "creamy" on 07 (#1) and the badge on the cover (#12).
  - POSTING.md has the AI label step and steps that work by hand.
