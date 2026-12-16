# Day 16: Quick Sort

Sort a list with quick sort, choosing the middle item as the pivot.

## Approach

- If the list has one item or is empty, it is already sorted.
- Pick the middle item as the pivot.
- Split the items into three groups: smaller than the pivot, equal
  to it, and larger than it.
- Recursively sort the smaller and larger groups, then join
  smaller + equal + larger.

Average time complexity is O(n log n) and space complexity is
O(n) in this version, where n is the number of items.

## Run

```bash
python3 day-16/quick_sort.py
```

The script runs its own `assert` self-tests and prints an example.
Expected output starts with `All tests passed.`
