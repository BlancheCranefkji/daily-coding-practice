# Day 17: Breadth-First Search

Explore a graph level by level with breadth-first search (BFS).

## Approach

- The graph is a dictionary mapping each node to its neighbours.
- A queue holds nodes waiting to be visited, starting with the
  start node.
- Pop the front node, record it, and enqueue each neighbour that
  has not been seen yet.
- A `visited` set stops nodes being queued twice, which matters
  when the graph has cycles.

Time complexity is O(V + E) and space complexity is O(V), where V
is the number of nodes and E is the number of edges.

## Run

```bash
python3 day-17/breadth_first_search.py
```

The script runs its own `assert` self-tests and prints an example.
Expected output starts with `All tests passed.`
