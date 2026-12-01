from valid_palindrome import is_palindrome


def test_examples():
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert not is_palindrome("race a car")


def test_only_punctuation():
    assert is_palindrome(" ")
    assert is_palindrome(".,")


def test_digits_count():
    assert not is_palindrome("0P")
