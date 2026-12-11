# Day 11: Merge Sort

Sort a list with merge sort, a divide-and-conquer algorithm.

## Approach

- If the list has one item or is empty, it is already sorted.
- Otherwise, split it in half and recursively sort each half.
- Merge the two sorted halves by repeatedly taking the smaller
  front item, then appending whatever is left over.

Time complexity is O(n log n) and space complexity is O(n), where n
is the number of items.

## Run

```bash
python3 day-11/merge_sort.py
```

The script runs its own `assert` self-tests and prints a sorted
example. Expected output starts with `All tests passed.`
