# GPU job library versions

Every published photo so far was made with **diffusers 0.43.0** (pinned in `jobs/launch.py`) on the image
`pytorch/pytorch:2.6.0-cuda12.4-cudnn9-runtime`, a100-large. The job log prints a `versions` line (diffusers,
transformers, accelerate, peft, torch): copy it here when it changes, with the job tag, and pin any library whose
change alters the photos.

| Date | Job tag | diffusers | transformers | accelerate | peft | torch | Notes |
|---|---|---|---|---|---|---|---|
| 7 Dec 2026 | pannacotta_v1 - v7 | 0.43.0 | (not logged) | (not logged) | (not logged) | 2.6.0 (image) | versions line added after v7 |
