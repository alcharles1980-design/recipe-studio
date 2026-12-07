# Recipe Studio: rules for every session

Albert's recipe Instagram account. Read `README.md` first (house style, pipeline, commands, prompt lessons).

- **House photo style is fixed** (Albert, 7 Dec 2026): reference-post format (seamless ivory-cream background, high
  three-quarter view, plate filling the width, dessert in a pool of sauce, small garnish on top) with our plating: smooth
  dome on a wide ivory coupe plate with a thin gold rim. Prompts live only in `jobs/house_style.py`; change them only when
  Albert asks.
- **Covers: whole dessert, no spoon, no bite taken** (Albert, 7 Dec 2026).
- Flavours in one post are all different (no repeats); each gets its own garnish.
- Spend: a Hugging Face job up to $1 may run without asking; above that, state the cost and wait for Albert's yes. Always
  set a job timeout (worst cost = price x timeout).
- Never print, log or commit a key or token. The Hugging Face token comes from the lab's key handoff
  (`quant-research-lab` docs/RESOURCES.md).
- Models must be licensed for commercial use (today: Z-Image-Turbo, Qwen-Image-Edit-2511, Lightning LoRA; all Apache 2.0).
- Every post goes out with Instagram's AI label on (photorealistic AI images, rule from 2 Dec 2026).
- Albert reads on his phone: report standout results first, short lines, contact sheets for review.
- Commits end with the `Co-Authored-By` and `Claude-Session` lines; push after every change.
