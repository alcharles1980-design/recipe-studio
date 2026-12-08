"""Speck scanner (error catalogue E62): finds lone dark dots on a smooth dessert, ignores a clean one."""
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from photo_check import BG_NOISE_MAX, background_noise, specks  # noqa: E402


def smooth_base(h=896, w=1792):
    y = np.linspace(0, 1, h)[:, None]
    img = np.zeros((h, w, 3), np.uint8)
    img[:] = (200, 228, 240)                                  # ivory-cream (BGR)
    img = (img * (0.92 + 0.08 * y)[..., None]).astype(np.uint8)  # gentle light falloff
    return cv2.GaussianBlur(img, (0, 0), 3)


def test_clean_base_has_no_specks():
    assert specks(smooth_base()) == []


def test_three_specks_are_found_at_the_known_places():
    img = smooth_base()
    for x, y in ((766, 413), (1098, 447), (770, 548)):          # where the panna cotta base had them
        cv2.circle(img, (x, y), 2, (40, 40, 40), -1)
    found = {(x, y) for x, y, _, _ in specks(img)}
    assert len(found) == 3
    for x, y in ((766, 413), (1098, 447), (770, 548)):
        assert any(abs(x - a) <= 2 and abs(y - b) <= 2 for a, b in found)


def test_a_dusted_texture_is_not_reported_as_specks():
    img = smooth_base()
    rng = np.random.default_rng(0)
    for _ in range(1500):                                    # a sifted dusting: many dots close together
        x, y = int(rng.integers(700, 1100)), int(rng.integers(390, 470))
        cv2.circle(img, (x, y), 1, (60, 120, 60), -1)
    assert len(specks(img)) <= 3


def test_retouch_removes_specks_and_reports_spots():
    """E62 / E70: the retouch tool removes the specks it is given and returns the spots it used."""
    from retouch import retouch
    img = smooth_base()
    for x, y in ((766, 413), (1098, 447)):
        cv2.circle(img, (x, y), 2, (40, 40, 40), -1)
    out, used, _ = retouch(img, [(764, 411, 4), (1100, 449, 4)])
    assert specks(out) == [] and len(used) == 2




def test_corrupted_background_is_flagged_and_a_clean_one_passes():   # E131
    clean = smooth_base()
    assert background_noise(clean) < BG_NOISE_MAX
    rng = np.random.default_rng(0)
    blocks = rng.integers(120, 255, (56, 112, 3), dtype=np.uint8)     # 16-px colour blocks, like the seed-0 edits
    noisy = clean.copy()
    noisy[:] = cv2.resize(blocks, (clean.shape[1], clean.shape[0]), interpolation=cv2.INTER_NEAREST)
    assert background_noise(noisy) > BG_NOISE_MAX
