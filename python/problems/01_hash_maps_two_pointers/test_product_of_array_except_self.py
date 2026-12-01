from product_of_array_except_self import product_except_self


def test_examples():
    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]


def test_two_zeros():
    assert product_except_self([0, 2, 0]) == [0, 0, 0]
