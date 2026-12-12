"""Day 12: two sum with a hash table.

Given a list of numbers and a target, find two different positions
whose values add up to the target. A dictionary remembers each
number seen so far, so the complement can be looked up in O(1).
"""


def two_sum(numbers, target):
    """Return a pair of indices (i, j) with numbers[i] + numbers[j] == target.

    Returns None when no such pair exists.
    """
    seen = {}
    for i, value in enumerate(numbers):
        complement = target - value
        if complement in seen:
            return (seen[complement], i)
        seen[value] = i
    return None


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 2, 4], 6) == (1, 2)
    assert two_sum([3, 3], 6) == (0, 1)
    assert two_sum([1, 2, 3], 7) is None
    assert two_sum([], 0) is None
    assert two_sum([-1, 0, 1, 2], 1) == (1, 2)
    print("All tests passed.")
    print(two_sum([2, 7, 11, 15], 9))
