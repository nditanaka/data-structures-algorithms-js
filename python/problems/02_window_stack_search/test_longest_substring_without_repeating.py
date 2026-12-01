from longest_substring_without_repeating import length_of_longest_substring


def test_examples():
    assert length_of_longest_substring("abcabcbb") == 3
    assert length_of_longest_substring("bbbbb") == 1
    assert length_of_longest_substring("pwwkew") == 3


def test_edge_cases():
    assert length_of_longest_substring("") == 0
    assert length_of_longest_substring("abba") == 2
