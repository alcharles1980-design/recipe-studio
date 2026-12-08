# Where each approved photo came from (Hugging Face Greattests/qrl-exp0070-job, recipe/outputs_<tag>_*.tar.gz)

| File | Job tag | Image | Notes |
|---|---|---|---|
| cover.jpg | mousse_v1 | covers/cover_s23.png | Albert's pick, 7 Dec 2026 20:22 ET ("Cover s23") |
| 01_darkchoc.jpg | mousse_v1 | masters/01_darkchoc_s23.png | the master; tiny air pockets against the glass are real mousse texture, kept |
| (cover note) | | | the scanner flags 9 air pockets on cover_s23 too: mousse texture, kept |

Clean base: mousse_v2 edits/00_clean_s0.png (from master s23), one glass-edge highlight inpainted -> `00_clean_r`
(BASE PASS; `assets/mousse/RETOUCH.json`). Flavour edits: mousse_v3 from `00_clean_r`, seeds 0, 1, 2.
Specs (exact prompts and seeds): `jobs/mousse_v<N>.json`, built by `jobs/spec_mousse.py`.
