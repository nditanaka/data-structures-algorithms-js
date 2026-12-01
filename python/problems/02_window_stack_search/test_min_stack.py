from min_stack import MinStack


def test_example():
    s = MinStack()
    s.push(-2)
    s.push(0)
    s.push(-3)
    assert s.get_min() == -3
    s.pop()
    assert s.top() == 0
    assert s.get_min() == -2


def test_repeated_minimum():
    s = MinStack()
    s.push(1)
    s.push(1)
    s.pop()
    assert s.get_min() == 1
