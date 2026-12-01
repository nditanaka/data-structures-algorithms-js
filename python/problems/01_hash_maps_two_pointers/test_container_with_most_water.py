from container_with_most_water import max_area


def test_examples():
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert max_area([1, 1]) == 1


def test_tall_ends():
    assert max_area([4, 3, 2, 1, 4]) == 16
