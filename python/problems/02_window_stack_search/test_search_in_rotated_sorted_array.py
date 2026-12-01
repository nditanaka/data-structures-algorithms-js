from search_in_rotated_sorted_array import search


def test_examples():
    assert search([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert search([4, 5, 6, 7, 0, 1, 2], 3) == -1
    assert search([1], 0) == -1


def test_not_rotated():
    assert search([1, 3, 5], 5) == 2
