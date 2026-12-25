from features.fridge_scanner.ingredients import merge, normalise
from features.fridge_scanner.planner import within_tolerance


def test_normalise_plurals_and_case():
    assert normalise("Tomatoes") == "tomato"
    assert normalise("Eggs!") == "egg"
    assert normalise("  Berries ") == "berry"


def test_normalise_synonyms():
    assert normalise("Capsicum") == "bell pepper"


def test_merge_drops_duplicates_and_blanks():
    assert merge(["Eggs", "egg", "", "Milk"]) == ["egg", "milk"]


def test_within_tolerance():
    assert within_tolerance(2050, 2000)
    assert not within_tolerance(2300, 2000)
