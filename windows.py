"""Small examples for the OSS Loop integration lab."""


def merge_windows(windows):
    """Return the union of overlapping or touching windows."""
    merged = []
    for start, end in sorted(windows):
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged
