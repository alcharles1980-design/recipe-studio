"""The error catalogue stays complete and true (skill/errors.yaml; tools/errors.py check).

Fails when a review finding is not classified, an automatic check names a rule or test that does not exist,
or skill/references/0_errors.md was not regenerated after the yaml changed."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import errors  # noqa: E402
ROOT = Path(__file__).resolve().parents[1]


def test_catalogue_is_complete_and_in_sync():
    problems = errors.check(errors.load(), errors.reviews())
    assert not problems, '\n'.join(problems)


def test_every_stage_has_a_checklist():
    entries = errors.load()
    for st in ('concept', 'ingredients', 'quantities', 'method', 'imagery', 'review'):
        assert errors.checklist(entries, [st]).strip(), st


def test_ingest_adds_tagged_findings_and_reports_new_ones(tmp_path, monkeypatch):
    y = tmp_path / 'errors.yaml'
    y.write_text(errors.YAML.read_text())
    monkeypatch.setattr(errors, 'YAML', y)
    rev = tmp_path / 'fake_2026-12-08_r2.md'
    rev.write_text('Verdict: FAIL\n| # | Severity | Error id | Slide | Field | Problem | Fix |\n|---|---|---|---|---|---|---|\n'
                   '| 1 | MINOR | E61 | x | y | beans look like eggs | z |\n| 2 | MAJOR | NEW | x | y | new | z |\n')
    added, new_rows = errors.ingest(rev)
    assert added == [('E61', 'fake r2#1')] and len(new_rows) == 1
    e61 = next(e for e in errors.load() if e['id'] == 'E61')
    assert 'fake r2#1' in e61['seen'] and 'pannacotta r1#2' in e61['seen']


def test_prompts_doc_is_current():
    import subprocess
    root = Path(__file__).resolve().parents[1]
    r = subprocess.run([sys.executable, 'tools/prompts_doc.py', '--check'], cwd=root, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def test_ingest_reads_the_findings_table_only(tmp_path, monkeypatch):   # E156
    import importlib, shutil, sys
    sys.path.insert(0, str(ROOT / 'tools'))
    import errors
    y = tmp_path / 'errors.yaml'; shutil.copy(errors.YAML, y)
    monkeypatch.setattr(errors, 'YAML', y)
    rev = tmp_path / 'demo_2026-12-08_r2.md'
    rev.write_text('# Review\nVerdict: PASS\n\n| # | Severity | Error id |\n|---|---|---|\n'
                   '| 1 | MINOR | NEW | x |\n\n## Follow-up\n| 1 | MINOR | NEW | old |\n| 2 | MAJOR | NEW | old |\n')
    added, new_rows = errors.ingest(rev)
    assert len(new_rows) == 1
