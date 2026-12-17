"""Day 17: breadth-first search.

Breadth-first search explores a graph level by level: first the
start node, then its neighbours, then their neighbours, and so on.
A queue holds the nodes waiting to be visited, and a set remembers
which nodes have already been seen.
"""

from collections import deque


def breadth_first_search(graph, start):
    """Return the nodes reachable from *start* in BFS order.

    *graph* maps each node to a list of its neighbours.
    """
    visited = {start}
    order = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in graph.get(node, []):
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
    return order


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }
    assert breadth_first_search(graph, "A") == ["A", "B", "C", "D", "E", "F"]
    assert breadth_first_search(graph, "F") == ["F", "C", "E", "A", "B", "D"]
    assert breadth_first_search({"X": []}, "X") == ["X"]
    assert breadth_first_search({}, "X") == ["X"]
    assert breadth_first_search({1: [2], 2: [3], 3: []}, 1) == [1, 2, 3]
    print("All tests passed.")
    print(breadth_first_search(graph, "A"))
