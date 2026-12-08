# Omelette post: photo sources (8 Dec 2026)

| Slide | File | Job | Image | Retouch |
|---|---|---|---|---|
| Cover | cover.jpg | omelette_v2 (Z-Image masters) | covers/cover_b_s7.png (Albert's pick, D31) | despeckle box + 5 spots (r1#4) |
| 01 French Herb | 01_herb.jpg | omelette_v2 | masters/01_herb_a_s51.png | 1 spot (RETOUCH.json) |
| 02-12 | <photo>.jpg | omelette_fm (Z-Image, one master per flavour, seed 51 = card 01's framing) | masters/<photo>_m_s51.png | spots / one ellipse (05 stray feta) in RETOUCH.json |

Edits from the clean base (jobs omelette_edits, omelette_edits2; base assets/omelette/00_clean_r.png) were not used:
v1 turned the egg into a honeycomb mesh and opened 4 of 11 into half-moons, seed 2 corrupted every frame (E131, E159);
v2 kept the oval but the mesh stayed at 2x. Text-to-image masters per flavour gave the natural egg of card 01.
Prompts: jobs/omelette_flavour_masters.json (built from spec_omelette.FLAVOURS with house_style.omelette_master_prompt).
Card changes to match the photos: masala 2 chilli slices; asparagus tips crossed; caprese basil sprig.
Round 1 fixes: card 10 stray crumb and its shadow inpainted (ellipse); cover dots despeckled (RETOUCH.json).
