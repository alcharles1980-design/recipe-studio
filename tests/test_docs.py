"""The instructions stay true (error catalogue E114): superseded advice never comes back."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import superseded  # noqa: E402


def test_no_superseded_advice_in_the_instructions():
    """E114"""
    hits = superseded.scan()
    assert not hits, '\n'.join(hits)
