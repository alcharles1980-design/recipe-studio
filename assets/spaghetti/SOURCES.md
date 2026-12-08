# Where each approved photo came from (Hugging Face Greattests/qrl-exp0070-job, recipe/outputs_<tag>_*.tar.gz)

| File | Job tag | Image | Notes |
|---|---|---|---|
| 01_marinara.jpg | spaghetti_v1 | masters/01_marinara_s23.png | the master |
| 02_bolognese.jpg | spaghetti_v4 | edits/02_bolognese_s1.png | retake: saucier ragù |
| 03_arrabbiata.jpg | spaghetti_v3 | edits/03_arrabbiata_s2.png | 4 chilli slices |
| 04_puttanesca.jpg | spaghetti_v3 | edits/04_puttanesca_s3.png | 3 olives on top, capers |
| 05_carbonara.jpg | spaghetti_v4 | edits/05_carbonara_s3.png | retake: crisp golden guanciale |
| 06_alfredo.jpg | spaghetti_v3 | edits/06_alfredo_s2.png | chopped parsley |
| 07_cacio.jpg | spaghetti_v4 | edits/07_cacio_s3.png | retake: fewer pepper specks |
| 08_pesto.jpg | spaghetti_v3 | edits/08_pesto_s1.png | golden pine nuts, basil sprig |
| 09_aglio.jpg | spaghetti_v3 | edits/09_aglio_s2.png | thin garlic slices |
| 10_mushroom.jpg | spaghetti_v4 | edits/10_mushroom_s2.png | retake: real thyme sprigs |
| cover.jpg | spaghetti_v1 | covers/cover_s51.png | provisional pick (bowl fills the frame); Albert to confirm |

Master: spaghetti_v1 masters/01_marinara_s23.png (neatest nest; s7 has a stray black fleck).
Clean base: spaghetti_v2 edits/00_clean_s0.png (plain spaghetti), 2 spots inpainted -> `00_clean_r`. The base gate still
flags one candidate at (896, 507): a shadow gap between strands, judged by eye as texture (the sauce edits cover it;
E144). Flavour edits: spaghetti_v3 from `00_clean_r`, seeds 1, 2, 3.
Specs (exact prompts and seeds): `jobs/spaghetti_v<N>.json`, built by `jobs/spec_spaghetti.py`.
Retake v4 (02, 05, 07, 10): v3 showed pellet-like mince, pale cheese-like guanciale, poppy-seed pepper and rosemary-like thyme.
