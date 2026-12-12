# Day 12: Two Sum

Find two numbers in a list that add up to a given target, using a
hash table (a Python dictionary).

## Approach

- Walk through the list once, keeping a dictionary of numbers seen
  so far and their indices.
- For each value, compute the complement: `target - value`.
- If the complement is already in the dictionary, its index and the
  current index are the answer.
- Otherwise, store the current value and its index and continue.
- If the walk finishes without a match, return `None`.

Time complexity is O(n) and space complexity is O(n), where n is
the length of the list.

## Run

```bash
python3 day-12/two_sum.py
```

The script runs its own `assert` self-tests and prints an example.
Expected output starts with `All tests passed.`
