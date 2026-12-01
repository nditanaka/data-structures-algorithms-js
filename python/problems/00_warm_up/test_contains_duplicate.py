from contains_duplicate import contains_duplicate


def test_examples():
    assert contains_duplicate([1, 2, 3, 1])
    assert not contains_duplicate([1, 2, 3, 4])


def test_edge_cases():
    assert not contains_duplicate([])
    assert not contains_duplicate([7])
