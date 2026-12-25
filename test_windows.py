from windows import merge_windows


def test_empty():
    assert merge_windows([]) == []


def test_touching_windows():
    assert merge_windows([(1, 4), (4, 8)]) == [(1, 8)]


def test_disjoint_windows():
    assert merge_windows([(8, 9), (1, 4)]) == [(1, 4), (8, 9)]


def test_partial_overlap():
    windows = [(3, 6), (1, 4)]
    assert merge_windows(windows) == [(1, 6)]
    assert windows == [(3, 6), (1, 4)]
