# Day 15: Binary Tree Traversal

Visit every node of a binary tree in three depth-first orders:
inorder, preorder and postorder.

## Approach

- Each node holds a value plus a left and a right child.
- Inorder visits the left subtree, then the node, then the right
  subtree. On a binary search tree this gives sorted order.
- Preorder visits the node first, then its subtrees.
- Postorder visits the node last, after both subtrees.
- An empty tree (`None`) gives an empty list, which stops the
  recursion.

Each traversal is O(n) time and O(h) call-stack space, where n is
the number of nodes and h is the height of the tree.

## Run

```bash
python3 day-15/tree_traversal.py
```

The script runs its own `assert` self-tests and prints an example.
Expected output starts with `All tests passed.`
