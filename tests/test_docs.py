"""The instructions stay true (error catalogue E114): superseded advice never comes back."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import superseded  # noqa: E402


def test_no_superseded_advice_in_the_instructions():
    """E114"""
    hits = superseded.scan()
    assert not hits, '\n'.join(hits)


def test_skill_package_has_every_reference_skill_md_points_to(tmp_path):
    """The account copy of the skill must be complete: every references/*.md that SKILL.md names is in the package."""
    import re
    import zipfile
    import package_skill
    p = package_skill.build(tmp_path / 'x.skill')
    names = set(zipfile.ZipFile(p).namelist())
    assert 'easy-recipes-post/SKILL.md' in names
    skill = (Path(__file__).resolve().parents[1] / 'skill' / 'SKILL.md').read_text()
    for ref in set(re.findall(r'references/(\d_[a-z_]+\.md)', skill)):
        assert f'easy-recipes-post/references/{ref}' in names, ref
    for doc in ('docs/WORKFLOW.md', 'docs/LEARNINGS.md', 'docs/AGENTS.md', 'review/prompts/full_review.md', 'errors.yaml'):
        assert f'easy-recipes-post/{doc}' in names, doc


def test_skill_md_has_no_dollar_digit():
    """E129: the skill tool replaces "$1", "$2" ... with the user's words."""
    import re
    skill = (Path(__file__).resolve().parents[1] / 'skill' / 'SKILL.md').read_text()
    assert not re.search(superseded.SKILL_DOLLAR, skill), re.findall(r'.{20}\$\d.{20}', skill)
