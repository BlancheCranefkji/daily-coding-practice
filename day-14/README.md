# Day 14: Reverse a Linked List

Reverse a singly linked list by flipping each node's pointer.

## Approach

- Walk the list once, keeping `previous`, `current` and `next_node`.
- Save `next_node` first, because flipping `current.next` would
  otherwise lose the rest of the list.
- Point `current.next` back at `previous`, then move all three
  references one step forward.
- When the walk ends, `previous` is the old tail and the new head.

Time complexity is O(n) and space complexity is O(1), where n is
the number of nodes: no new nodes are created.

## Run

```bash
python3 day-14/reverse_linked_list.py
```

The script runs its own `assert` self-tests and prints an example.
Expected output starts with `All tests passed.`
