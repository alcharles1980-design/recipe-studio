"""Superseded advice must not come back into the instructions (error catalogue E114).

When a review proves a piece of advice wrong, the advice is rewritten and its old wording goes in SUPERSEDED below,
so it cannot quietly return in a doc an agent reads. History files (the catalogue, reviews, audits, learnings,
Albert's requests) may still quote it.

  python tools/superseded.py        # list any superseded wording in the instruction docs (exit 1 if found)
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# old wording -> why it is wrong (catalogue id)
SUPERSEDED = {
    'as made with a vegetable peeler': 'peeler shavings never rendered; use snapped shards (E01, E56)',
    'Wild Blueberry': 'the photos show cultivated-size berries (E96)',
    'wisps of very fine dark-green lime zest': 'gave a dill sprig; zest is off the photo (E01)',
    'dome mould': 'the photos show a flat-topped form; describe moulds by size (E51)',
    'from set v2': 'photo sources are in assets/<dish>/SOURCES.md (E70)',
    '("no specks")': 'negations backfire; edit from the retouched clean base (E75, E79)',
    'edited from the master': 'flavours are edited from the retouched clean base (E79, E62)',
    'For curls, run a peeler': 'peeler curls never rendered (E01, E56)',
}
# E129: the skill tool replaces "$1", "$2" ... in SKILL.md with the user's words - no dollar sign before a digit there
SKILL_DOLLAR = r'\$\d'
# where an old phrase is still right: the locked house-style prompts name Albert's plating "dome" (D4-D6); only he
# changes them
ALLOWED = {'dome mould': ['jobs/house_style.py', 'jobs/spec_pannacotta.py']}
# instruction docs an agent follows (history files are left out on purpose)
SCAN = ['AGENTS.md', 'CLAUDE.md', 'HANDOVER.md', 'README.md', 'skill/SKILL.md', 'skill/references/[1-9]*.md',
        'docs/WORKFLOW.md', 'docs/CHECKLIST.md', 'docs/INSTAGRAM_RULES.md', 'dishes/*.md', 'review/INDEPENDENT_REVIEW.md',
        'review/prompts/*.md', 'content/*.json', 'jobs/house_style.py', 'jobs/spec_*.py']


def scan():
    hits = []
    for pattern in SCAN:
        for f in sorted(ROOT.glob(pattern)):
            text = f.read_text()
            rel = str(f.relative_to(ROOT))
            for old, why in SUPERSEDED.items():
                if old.lower() in text.lower() and rel not in ALLOWED.get(old, []):
                    hits.append(f'{f.relative_to(ROOT)}: "{old}" - {why}')
    return hits


if __name__ == '__main__':
    hits = scan()
    for h in hits:
        print('SUPERSEDED', h)
    print(f'{len(hits)} superseded phrase(s) in the instructions')
    sys.exit(1 if hits else 0)
