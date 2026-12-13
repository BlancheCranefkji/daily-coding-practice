# Day 13: Queue

Implement a first-in, first-out queue in Python.

## Approach

- The queue is backed by `collections.deque`.
- `enqueue` appends to the back; `dequeue` pops from the front, so
  items leave in the same order they arrived.
- `peek` looks at the front item without removing it.
- `dequeue` and `peek` on an empty queue return `None` instead of
  raising an error.
- Both `enqueue` and `dequeue` are O(1).

## Run

```bash
python3 day-13/queue.py
```

The script runs its own `assert` self-tests and prints an example.
Expected output starts with `All tests passed.`
