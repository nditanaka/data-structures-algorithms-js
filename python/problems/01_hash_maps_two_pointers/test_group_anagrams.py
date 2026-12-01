from group_anagrams import group_anagrams


def normalize(groups):
    return sorted(sorted(g) for g in groups)


def test_example():
    got = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert normalize(got) == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]


def test_empty_string():
    assert normalize(group_anagrams([""])) == [[""]]
