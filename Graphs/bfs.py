"""
Breadth-First Search (BFS)
--------------------------
Time Complexity:  O(V + E)  where V = vertices, E = edges
Space Complexity: O(V)

How it works:
    Starting from a source node, BFS explores all neighbors at the current
    depth level before moving on to nodes at the next depth level.
    It uses a queue to keep track of nodes to visit next.

Applications:
    - Shortest path in an unweighted graph
    - Level-order traversal of a tree
    - Finding all connected components
"""

from collections import deque


def bfs(graph, start):
    """
    Perform BFS on a graph represented as an adjacency list.
    Returns a list of nodes in the order they were visited.

    :param graph: dict mapping each node to a list of its neighbors
    :param start: the starting node
    """
    visited = set()
    order = []
    queue = deque([start])
    visited.add(start)

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


def bfs_shortest_path(graph, start, end):
    """
    Find the shortest path between start and end using BFS.
    Returns a list representing the path, or None if no path exists.

    :param graph: dict mapping each node to a list of its neighbors
    :param start: starting node
    :param end:   target node
    """
    if start == end:
        return [start]

    visited = {start}
    queue = deque([[start]])

    while queue:
        path = queue.popleft()
        node = path[-1]
        for neighbor in graph.get(node, []):
            if neighbor == end:
                return path + [neighbor]
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return None


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }

    print("BFS traversal from A:", bfs(graph, "A"))
    print("Shortest path A -> F:", bfs_shortest_path(graph, "A", "F"))
    print("Shortest path A -> D:", bfs_shortest_path(graph, "A", "D"))
