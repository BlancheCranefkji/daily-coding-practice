"""Day 14: reverse a linked list.

A linked list is a chain of nodes, each pointing to the next one.
Reversing it means flipping every pointer, so the last node becomes
the head. The walk keeps three references: the previous node, the
current node, and the next node (saved before the pointer flips).
"""


class Node:
    """One node in a singly linked list."""

    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


def from_list(values):
    """Build a linked list from a Python list, returning its head."""
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def to_list(head):
    """Return the values in a linked list as a Python list."""
    values = []
    node = head
    while node is not None:
        values.append(node.value)
        node = node.next
    return values


def reverse(head):
    """Reverse a linked list in place and return the new head."""
    previous = None
    current = head
    while current is not None:
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node
    return previous


if __name__ == "__main__":
    assert to_list(reverse(from_list([]))) == []
    assert to_list(reverse(from_list([1]))) == [1]
    assert to_list(reverse(from_list([1, 2, 3]))) == [3, 2, 1]
    assert to_list(reverse(from_list([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(reverse(from_list(["a", "b", "c"]))) == ["c", "b", "a"]
    print("All tests passed.")
    print(to_list(reverse(from_list([1, 2, 3]))))
