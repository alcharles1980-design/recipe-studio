# Prompt: cold-start hand-over audit (after any big change to the process, and before starting a new dish)

A fresh agent with no context tries to pick the work up from the repo alone and reports every gap. The first one
(7 Dec 2026, docs/audits/handover_audit_2026-12-07.md) found 22 gaps that no post review could see. Launch a NEW
general-purpose agent with the text below; write the report to docs/audits/handover_audit_<date>.md (not reviews/).

---
You are a brand-new agent taking over a project you know nothing about. The owner wants any AI agent, tool or person to
be able to pick this work up from the repository alone, and wants the project's error catalogue to stop the same
mistakes happening again. Test both claims honestly and report the gaps. Do NOT edit any project file; write only your
report; do not run git; do not launch GPU jobs or spend money; do not print or read key files.

Repo: /home/claude/recipe-studio
Part 1 - cold start. Start ONLY from AGENTS.md and follow its reading order. Then:
 a) What is this project, where does it stand, what is the next step?
 b) Suppose the owner says "do <next dish> next". Write the exact sequence of commands and files from docs/WORKFLOW.md
    and skill/SKILL.md; flag every point where you would be stuck, unsure, or need to ask (missing command or file, a
    script that does not accept the arguments shown, contradictions, steps specific to an earlier dish).
 c) Run the read-only commands the docs mention (pytest, tools/errors.py checklist / review / metrics / check,
    tools/prompts_doc.py --check, tools/superseded.py, tools/validate.py, tools/photo_check.py post, jobs/launch.py with
    no arguments) and report any that fail or differ from the docs.
 d) Pick 3 published photos and confirm docs/PROMPTS.md gives the exact prompt, seed, base and retouch for each.
Part 2 - the error catalogue (skill/errors.yaml -> skill/references/0_errors.md):
 e) Check at least 12 random review findings against the entries that list them: right classification? would the
    prevent rule have prevented it?
 f) For 5 `check: auto` entries, confirm the tagged test case really catches that error.
 g) What is missing (a kind of mistake with no entry, a thin stage)? Suggest entries (title, stage, prevent rule).
Report: a verdict (READY / READY WITH GAPS / NOT READY), a gaps table (# | Severity HIGH/MEDIUM/LOW | Area | Gap |
Suggested fix), answers a-g. Reply with the verdict, the table and the 3 most important fixes.
