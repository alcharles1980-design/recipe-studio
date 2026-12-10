Objective: Pilot the agent-team template on recipe-studio
Current task: PR open; CI to confirm (repo tests with rendering, template tests, secret scan)
Project: recipe-studio
Branch: agent-team-pilot
Started: 2026-12-10
Status: verifying

## Plan
1. Install v5.2 with --project recipe-studio --public — owner: builder — done when: AGENTS.md keeps its own text + one agent-team block
2. Map recipe-studio's own files and checks in .agent-team.yaml — owner: builder — done when: adapter check 0 problems
3. Prove nothing broke: the repo's own 157 tests, its session.py start/end, the template's self-tests — owner: verifier
4. Commit through the git hooks, open a PR, CI green (repo tests + template tests + secret scan) — owner: builder
5. Two weeks of real posts with retros, then compare: retro coverage, repeated corrections, time per post — owner: Albert + archivist

## Done
- 2026-12-10: reinstalled with the fixed v5.2 (auto-detect found HANDOVER, DECISIONS, LEARNINGS, session.py, pytest); --update verified (adapter + AGENTS.md block kept)
- Verified: 157/157 repo tests, 60/60 template self-tests here, Stop gate → retro → pass, session.sh end runs tools/session.py end
- 2026-12-10: survey found recipe-studio's own continuity system, so template v5.2 gained the adapter; installed on this branch

## Next step
- Merge the template PR #2, then the recipe-studio pilot PR; then make the next post with the retro after each stage

## Blockers / needs Albert
- Pre-existing on main: tools/session.py end reports unfetched GPU jobs friedrice_v1, friedrice_retake1 (jobs/JOBS.tsv). Fetch or mark them, Albert's call
- Review and merge the pilot PR
