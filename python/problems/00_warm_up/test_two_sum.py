from two_sum import two_sum


def test_examples():
    assert sorted(two_sum([2, 7, 11, 15], 9)) == [0, 1]
    assert sorted(two_sum([3, 2, 4], 6)) == [1, 2]


def test_same_value_twice():
    assert sorted(two_sum([3, 3], 6)) == [0, 1]


def test_negatives():
    assert sorted(two_sum([-4, 1, 9, 5], 5)) == [0, 2]
