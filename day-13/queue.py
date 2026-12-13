"""Day 13: a queue.

A queue is a first-in, first-out structure: items leave in the
same order they arrived, like people waiting in a line. It is built
on collections.deque, whose append and popleft are both O(1).
"""

from collections import deque


class Queue:
    """A small FIFO queue."""

    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        """Add *item* to the back of the queue."""
        self._items.append(item)

    def dequeue(self):
        """Remove and return the front item, or None if empty."""
        if self.is_empty():
            return None
        return self._items.popleft()

    def peek(self):
        """Return the front item without removing it, or None if empty."""
        if self.is_empty():
            return None
        return self._items[0]

    def is_empty(self):
        """Return True when the queue holds no items."""
        return not self._items

    def __len__(self):
        return len(self._items)


if __name__ == "__main__":
    q = Queue()
    assert q.is_empty()
    assert q.dequeue() is None
    assert q.peek() is None
    q.enqueue("first")
    q.enqueue("second")
    q.enqueue("third")
    assert len(q) == 3
    assert q.peek() == "first"
    assert q.dequeue() == "first"
    assert q.dequeue() == "second"
    assert q.peek() == "third"
    assert q.dequeue() == "third"
    assert q.is_empty()
    print("All tests passed.")
    q.enqueue(1)
    q.enqueue(2)
    print(q.dequeue(), q.dequeue())
