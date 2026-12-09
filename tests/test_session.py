"""tools/session.py: pick-up and hand-off reads the stage of a post from its files (skill Section S)."""
import subprocess
import sys


def run(*a):
    return subprocess.run([sys.executable, 'tools/session.py', *a], capture_output=True, text=True)


def test_status_of_a_delivered_post():
    out = run('status', 'friedrice').stdout
    assert '[x] 7 review' in out and '[x] 9 delivered' in out and 'Next: Delivered' in out


def test_start_reads_the_now_block():
    out = run('start').stdout
    assert 'HANDOVER "Now" block' in out and 'MISSING' not in out


def test_review_rounds_in_order():
    sys.path.insert(0, 'tools')
    import session
    rounds = session.reviews('friedrice')
    assert [r[0] for r in rounds] == sorted(r[0] for r in rounds) and rounds[-1][1] == 'PASS'


def test_usage_on_bad_args():
    assert run('nonsense').returncode == 2
