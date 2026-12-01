from valid_parentheses import is_valid


def test_examples():
    assert is_valid("()[]{}")
    assert is_valid("{[]}")
    assert not is_valid("(]")
    assert not is_valid("([)]")


def test_unbalanced():
    assert not is_valid("(")
    assert not is_valid(")")
