"""Day 11: merge sort.

Merge sort splits a list in half, sorts each half, then merges the
two sorted halves. Splitting keeps going until a list has one item
or is empty, which is already sorted.
"""


def merge_sort(values):
    """Return a new list with the items of *values* in order."""
    if len(values) <= 1:
        return list(values)
    middle = len(values) // 2
    left = merge_sort(values[:middle])
    right = merge_sort(values[middle:])
    return _merge(left, right)


def _merge(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


if __name__ == "__main__":
    assert merge_sort([]) == []
    assert merge_sort([1]) == [1]
    assert merge_sort([3, 1, 2]) == [1, 2, 3]
    assert merge_sort([5, 2, 9, 1, 5, 6]) == [1, 2, 5, 5, 6, 9]
    assert merge_sort([9, 8, 7, 6]) == [6, 7, 8, 9]
    assert merge_sort(["pear", "apple", "fig"]) == ["apple", "fig", "pear"]
    print("All tests passed.")
    print(merge_sort([5, 2, 9, 1, 5, 6]))
