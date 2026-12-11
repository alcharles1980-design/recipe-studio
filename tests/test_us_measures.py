import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))


def test_salted_butter_is_butter_not_salt():   # E158, cookie post: 'Salted butter' matched the salt density
    from us_measures import us_measure
    assert us_measure('Salted butter, softened', '113 g')[0] == '½ cup'


def test_brown_soft_sugar_cups_say_packed():   # E15, cookie r2#6
    from us_measures import us_measure
    assert us_measure('Light brown soft sugar', '150 g')[0] == '⅔ cup packed'


def test_packed_sugar_with_a_tail_uses_whole_tbsp():   # cookie r2#5/#6: 120 g fits the column as 9 tbsp packed
    from us_measures import us_measure
    assert us_measure('Light brown soft sugar', '120 g')[0] == '9 tbsp packed'


def test_specific_key_beats_general_key():   # E158, burger r1#1: 'coriander' (fresh) listed before 'ground coriander'
    from us_measures import us_measure
    assert us_measure('Ground coriander', '4 g')[0] == '2 tsp'


def test_tbsp_density_rows_E212():
    """E212 (cheesecake r1#1-3): a ('tbsp', g) density is grams per tablespoon, not per cup."""
    from us_measures import DENSITY, us_measure
    assert us_measure('Lemon curd', '150 g')[0] == '½ cup'
    for _, rule in DENSITY:
        assert rule is None or rule[0] in ('tsp', 'tbsp', 'cup', 'oz', 'each'), rule


def test_whole_items_get_a_count_E214():
    from us_measures import us_measure
    assert us_measure('Speculoos biscuits', '250 g')[0] == 'about 32'
