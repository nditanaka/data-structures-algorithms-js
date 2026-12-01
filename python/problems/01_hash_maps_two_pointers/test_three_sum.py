from three_sum import three_sum


def normalize(triplets):
    return sorted(sorted(t) for t in triplets)


def test_examples():
    assert normalize(three_sum([-1, 0, 1, 2, -1, -4])) == [[-1, -1, 2], [-1, 0, 1]]
    assert three_sum([0, 1, 1]) == []


def test_no_duplicate_triplets():
    assert normalize(three_sum([0, 0, 0, 0])) == [[0, 0, 0]]
