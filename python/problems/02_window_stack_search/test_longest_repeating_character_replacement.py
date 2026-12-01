from longest_repeating_character_replacement import character_replacement


def test_examples():
    assert character_replacement("ABAB", 2) == 4
    assert character_replacement("AABABBA", 1) == 4


def test_no_replacements():
    assert character_replacement("AAB", 0) == 2
