from valid_anagram import is_anagram


def test_examples():
    assert is_anagram("anagram", "nagaram")
    assert not is_anagram("rat", "car")


def test_different_lengths():
    assert not is_anagram("a", "ab")


def test_empty():
    assert is_anagram("", "")
