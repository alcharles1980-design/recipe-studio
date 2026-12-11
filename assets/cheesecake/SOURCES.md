# Cheesecake photos: sources (D77-D80)

Z-Image-Turbo masters, house style `cheesecake_master_prompt` (jobs/house_style.py), all on H200.
- cheesecake_v1 (`jobs/spec_cheesecake.py`): 9 styles x 3 seeds + 4 covers. Basque and Japanese drew a biscuit base the
  recipes do not have; the speculoos biscuit drew as a docked cracker.
- cheesecake_r1 (`jobs/spec_cheesecake_retake.py`): "crustless" wording still drew a base on 02 and 03; 07 fixed.
- cheesecake_nb (`jobs/spec_cheesecake_nobase.py`, Qwen-Image-Edit-2511 + Lightning): base edited out of the r3 photos
  (Albert, D80). 03 done (nb1); 02 left a pool of cream on the plate.
- cheesecake_np (`jobs/spec_cheesecake_noplate.py`): second edit on 02, plate cleaned (c21 = from nb1, seed 1).

| File | Job | Image |
|---|---|---|
| cover.jpg | cheesecake_v1 | cover_newyork_s23 (Albert) |
| 01_newyork | cheesecake_v1 | 01_newyork_s23 |
| 02_basque | cheesecake_np | 02_basque_c21 (r3 -> nb1 -> c21) |
| 03_japanese | cheesecake_nb | 03_japanese_nb1 (from cheesecake_r1 03_japanese_r3) |
| 04_ricotta | cheesecake_v1 | 04_ricotta_s7 |
| 05_berry, 06_chocolate, 08_caramel, 09_lemon | cheesecake_v1 | <name>_s51 |
| 07_speculoos | cheesecake_r1 | 07_speculoos_r3 |
