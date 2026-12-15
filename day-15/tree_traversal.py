"""Day 15: binary tree traversal.

A binary tree node has a value and up to two children, left and
right. The three depth-first traversals differ only in when the
node itself is visited: before its children (preorder), between
them (inorder), or after them (postorder).
"""


class Node:
    """One node in a binary tree."""

    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def inorder(node):
    """Visit left subtree, then the node, then right subtree."""
    if node is None:
        return []
    return inorder(node.left) + [node.value] + inorder(node.right)


def preorder(node):
    """Visit the node, then left subtree, then right subtree."""
    if node is None:
        return []
    return [node.value] + preorder(node.left) + preorder(node.right)


def postorder(node):
    """Visit left subtree, then right subtree, then the node."""
    if node is None:
        return []
    return postorder(node.left) + postorder(node.right) + [node.value]


if __name__ == "__main__":
    #        4
    #      /   \
    #     2     6
    #    / \   / \
    #   1   3 5   7
    tree = Node(
        4,
        Node(2, Node(1), Node(3)),
        Node(6, Node(5), Node(7)),
    )
    assert inorder(tree) == [1, 2, 3, 4, 5, 6, 7]
    assert preorder(tree) == [4, 2, 1, 3, 6, 5, 7]
    assert postorder(tree) == [1, 3, 2, 5, 7, 6, 4]
    assert inorder(None) == []
    assert preorder(Node("x")) == ["x"]
    assert postorder(Node(1, Node(2))) == [2, 1]
    print("All tests passed.")
    print("inorder:", inorder(tree))
