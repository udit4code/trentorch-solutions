def frequency_extremes(nums: list[int]) -> list[int]:
    """
    nums: list[int]

    Returns list[int]: [most frequent value, least frequent value].
    """
    from collections import Counter 
    counts = Counter(nums)
    most_frequent = max(counts, key=lambda x: (counts[x], -x))
    least_frequent = min(counts, key=lambda x: (counts[x], x))
    return [most_frequent, least_frequent]
