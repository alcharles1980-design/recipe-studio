# Where each approved photo came from (Hugging Face Greattests/qrl-exp0070-job, recipe/outputs_<tag>_*.tar.gz)

| File | Job tag | Image | Notes |
|---|---|---|---|
| cover.jpg | mousse_v1 | covers/cover_s23.png | Albert's pick, 7 Dec 2026 20:22 ET ("Cover s23") |
| 01_darkchoc.jpg | mousse_v1 | masters/01_darkchoc_s23.png | the master; tiny air pockets against the glass are real mousse texture, kept |
| (cover note) | | | the scanner flags 9 air pockets on cover_s23 too: mousse texture, kept |
| 02_whitechoc.jpg | mousse_v4 | edits/02_whitechoc_s2.png | from the retouched clean base 00_clean_r |
| 03_caramel.jpg | mousse_v4 | edits/03_caramel_s2.png | from the retouched clean base 00_clean_r |
| 04_cookies.jpg | mousse_v7 | edits/04_cookies_c_s3.png | from 00_clean_r; plain cream, crumb layer on top (review r1 #1: the folded-crumb versions v4-v6 showed seed-like dots) |
| 05_strawberry.jpg | mousse_v4 | edits/05_strawberry_s2.png | from the retouched clean base 00_clean_r |
| 06_lemon.jpg | mousse_v3 | edits/06_lemon_s1.png | from the retouched clean base 00_clean_r |
| 07_mango.jpg | mousse_v4 | edits/07_mango_s3.png | from 00_clean_r; flecks removed with a despeckle box (RETOUCH.json) |
| 08_blueberry.jpg | mousse_v4 | edits/08_blueberry_s1.png | from the retouched clean base 00_clean_r |
| 09_pistachio.jpg | mousse_v5 | edits/09_pistachio_s3.png | from 00_clean_r; flecks removed with a despeckle box (RETOUCH.json) |
| 10_cherry.jpg | mousse_v4 | edits/10_cherry_s1.png | from 00_clean_r; knob on the stem tip inpainted (RETOUCH.json) |

Clean base: mousse_v2 edits/00_clean_s0.png (from master s23), one glass-edge highlight inpainted -> `00_clean_r`
(BASE PASS; `assets/mousse/RETOUCH.json`). Flavour edits: mousse_v3 from `00_clean_r`, seeds 0, 1, 2.
Specs (exact prompts and seeds): `jobs/mousse_v<N>.json`, built by `jobs/spec_mousse.py`.
Retakes: v4 (smooth-mousse wording, plain cookie, shelled pistachios; seed 0 dropped after E131), v5 (pistachio: the panna cotta chopped-kernel wording; cookies retake rejected - blotchy). Cards changed to match the photos: 4 mango cubes, blended unsieved blueberry and cherry (skin flecks), chopped pistachios.
Round 1 fixes: v6 (cookies, two wordings, still dotted), v7 (cookies as plain cream under a crumb layer: used).
Round 2: v8 (crumbs-only edit of v7 s3, 3 seeds): slabs of chocolate bar or no change - not used; the crumb look goes to Albert (HANDOVER 2a, question 6).
