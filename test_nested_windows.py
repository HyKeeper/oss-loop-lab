from windows import merge_windows


def test_nested_window_does_not_break_later_overlap():
    assert merge_windows([(1, 10), (2, 3), (8, 12)]) == [(1, 12)]
    assert merge_windows([(0, 8), (2, 4)]) == [(0, 8)]
