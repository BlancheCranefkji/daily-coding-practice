"""Day 16: quick sort.

Quick sort picks a pivot, splits the other items into those smaller
than the pivot and those larger, sorts each part, and joins them
around the pivot. The pivot ends up in its final position.
"""


def quick_sort(values):
    """Return a new list with the items of *values* in order."""
    if len(values) <= 1:
        return list(values)
    pivot = values[len(values) // 2]
    smaller = [value for value in values if value < pivot]
    equal = [value for value in values if value == pivot]
    larger = [value for value in values if value > pivot]
    return quick_sort(smaller) + equal + quick_sort(larger)


if __name__ == "__main__":
    assert quick_sort([]) == []
    assert quick_sort([1]) == [1]
    assert quick_sort([3, 1, 2]) == [1, 2, 3]
    assert quick_sort([5, 2, 9, 1, 5, 6]) == [1, 2, 5, 5, 6, 9]
    assert quick_sort([9, 8, 7, 6]) == [6, 7, 8, 9]
    assert quick_sort(["pear", "apple", "fig"]) == ["apple", "fig", "pear"]
    print("All tests passed.")
    print(quick_sort([5, 2, 9, 1, 5, 6]))
