# MEMORY.md: what the team has learned in this repo (durable only)

One line per learning, dated. Task status goes in sessions/. scripts/learn.py adds retro lessons below.

## Learnings (auto)
- 2026-12-10 · Rendered slides are gitignored but tests/test_caption.py reads them: render all posts before pytest in a fresh clone (CI ci_setup does this) _(agent-team-pilot, claude-opus-5-5)_
- 2026-12-10 · Full-history gitleaks on recipe-studio main: 87 commits, no leaks (2026-12-10) _(agent-team-pilot, claude-opus-5-5)_
- 2026-12-10 · Z-Image draws couscous as giant pearls: check the grain variety at 2x before writing the method (E198) _(main, claude-opus-5-5)_
- 2026-12-10 · HF job downloads broke on httpx2 2.13 + old brotli in the image: launch.py upgrades brotli _(main, claude-opus-5-5)_
- 2026-12-10 · A100 queue can sit 10+ min; H200 ran 37 images in 224 s for $0.31 _(main, claude-opus-5-5)_
- 2026-12-10 · Z-Image draws bone-in drumsticks for fried chicken; check bones at 2x before approval _(main, claude-opus-5-5)_
- 2026-12-10 · errors.yaml values with a colon break YAML (again): use a dash _(main, claude-opus-5-5)_
- 2026-12-11 · Z-Image draws a biscuit base under crustless cheesecakes; Qwen removal edit fixes it _(main, claude-opus-5-5)_
- 2026-12-11 · us_measures read a tbsp density as per cup (E212) and fill overwrote a hand-set count (E214) _(main, claude-opus-5-5)_
