from collections import Counter

def rearrange_by_frequency(nums: list[int]) -> list[int]:
    counts = Counter(nums)
    return sorted(nums, key=lambda x: (-counts[x], x))
