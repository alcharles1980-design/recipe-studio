"""Build the skill package Albert saves to his account: skill/easy-recipes-post.skill.

  python tools/package_skill.py            # writes skill/easy-recipes-post.skill and lists its files

The package is a zip with one folder, easy-recipes-post/, holding SKILL.md at its top and everything SKILL.md points to
that is not code: the references, the error catalogue, the dish briefs, the review brief and prompts, and the docs an
agent needs (AGENTS, WORKFLOW, LEARNINGS, INSTAGRAM_RULES). Code and data stay in the repo, which the skill clones.
"""
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'skill' / 'easy-recipes-post.skill'
TOP = 'easy-recipes-post'
FILES = {  # repo path (glob) -> folder inside the package
    'skill/SKILL.md': '', 'skill/errors.yaml': '', 'skill/references/*.md': 'references',
    'dishes/*.md': 'dishes', 'review/INDEPENDENT_REVIEW.md': 'review', 'review/prompts/*.md': 'review/prompts',
    'AGENTS.md': 'docs', 'docs/WORKFLOW.md': 'docs', 'docs/LEARNINGS.md': 'docs', 'docs/INSTAGRAM_RULES.md': 'docs',
}


def members():
    out = []
    for pattern, folder in FILES.items():
        for f in sorted(ROOT.glob(pattern)):
            out.append((f, '/'.join(p for p in (TOP, folder, f.name) if p)))
    return out


def build(path=OUT):
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
        for f, arc in members():
            z.write(f, arc)
    return path


if __name__ == '__main__':
    p = build()
    for _, arc in members():
        print(arc)
    print(f'wrote {p.relative_to(ROOT)} ({p.stat().st_size} bytes, {len(members())} files)')
    sys.exit(0)
