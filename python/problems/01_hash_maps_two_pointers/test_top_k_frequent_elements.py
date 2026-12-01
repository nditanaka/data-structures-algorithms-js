from top_k_frequent_elements import top_k_frequent


def test_examples():
    assert sorted(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert top_k_frequent([1], 1) == [1]


def test_negatives():
    assert sorted(top_k_frequent([4, -1, -1, 4, 4, 2], 2)) == [-1, 4]
