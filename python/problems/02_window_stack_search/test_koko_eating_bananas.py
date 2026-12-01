from koko_eating_bananas import min_eating_speed


def test_examples():
    assert min_eating_speed([3, 6, 7, 11], 8) == 4
    assert min_eating_speed([30, 11, 23, 4, 20], 5) == 30
    assert min_eating_speed([30, 11, 23, 4, 20], 6) == 23


def test_one_pile():
    assert min_eating_speed([10], 10) == 1
