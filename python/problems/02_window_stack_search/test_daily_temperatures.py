from daily_temperatures import daily_temperatures


def test_examples():
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert daily_temperatures([30, 40, 50, 60]) == [1, 1, 1, 0]


def test_falling():
    assert daily_temperatures([60, 50, 40]) == [0, 0, 0]
