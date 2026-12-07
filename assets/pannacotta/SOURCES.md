# Where each approved photo came from (Hugging Face Greattests/qrl-exp0070-job, recipe/outputs_<tag>_*.tar.gz)

| File | Job tag | Image | Notes |
|---|---|---|---|
| 01_vanilla.jpg | pannacotta_v2 | masters/01_vanilla_s7.png | the master |
| cover.jpg | pannacotta_cover_v3 | covers/cover_s23.png | Albert's pick (D8); one tabletop crumb inpainted |
| 02_chocolate.jpg | pannacotta_v4 | edits/02_chocolate_s0.png | from clean base 00_clean_s0; dome specks inpainted |
| 03_pistachio.jpg | pannacotta_v6 | edits/03_pistachio_s0.png | from the retouched clean base 00_clean_r |
| 04_espresso.jpg | pannacotta_v7 | edits/04_espresso_s1.png | from the retouched clean base 00_clean_r |
| 05_coconut.jpg | pannacotta_v7 | edits/05_coconut_a_s1.png | from the retouched clean base; coconut only, no zest |
| 06_mango.jpg | pannacotta_v3 | edits/06_mango_s0.png | from the master |
| 07_matcha.jpg | pannacotta_v7 | edits/07_matcha_s0.png | from the retouched clean base |
| 08_raspberry.jpg | pannacotta_v4 | edits/08_raspberry_s0.png | from clean base; 3 specks inpainted (OpenCV) |
| 09_passionfruit.jpg | pannacotta_v3 | edits/09_passionfruit_s0.png | from the master |
| 10_blueberry.jpg | pannacotta_v4 | edits/10_blueberry_s0.png | from clean base; 3 specks inpainted (OpenCV) |

Specs (exact prompts and seeds): `jobs/pannacotta_v<N>.json`; the v6 / v7 edits start from `00_clean_r` (Hugging Face `recipe/pannacotta_v7_00_clean_r.png`).
Retouches (exact spots, re-doable with `tools/retouch.py`): `assets/pannacotta/RETOUCH.json`.
