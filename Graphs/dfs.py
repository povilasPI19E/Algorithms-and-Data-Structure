"""
Depth-First Search (DFS)
------------------------
Time Complexity:  O(V + E)  where V = vertices, E = edges
Space Complexity: O(V)

How it works:
    Starting from a source node, DFS explores as far as possible along each
    branch before backtracking. It can be implemented with a stack (iterative)
    or via recursion.

Applications:
    - Detecting cycles in a graph
    - Topological sorting
    - Solving mazes / puzzles
    - Finding connected components
"""


def dfs_recursive(graph, start, visited=None):
    """
    Perform DFS on a graph using recursion.
    Returns a list of nodes in the order they were visited.

    :param graph:   dict mapping each node to a list of its neighbors
    :param start:   the starting node
    :param visited: set of already-visited nodes (used internally)
    """
    if visited is None:
        visited = set()
    visited.add(start)
    order = [start]
    for neighbor in graph.get(start, []):
        if neighbor not in visited:
            order.extend(dfs_recursive(graph, neighbor, visited))
    return order


def dfs_iterative(graph, start):
    """
    Perform DFS on a graph using an explicit stack (iterative).
    Returns a list of nodes in the order they were visited.

    :param graph: dict mapping each node to a list of its neighbors
    :param start: the starting node
    """
    visited = set()
    order = []
    stack = [start]

    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            order.append(node)
            # Push neighbors in reverse so the first neighbor is processed first
            for neighbor in reversed(graph.get(node, [])):
                if neighbor not in visited:
                    stack.append(neighbor)

    return order


def has_cycle(graph):
    """
    Detect whether an undirected graph has a cycle using DFS.
    Returns True if a cycle exists, False otherwise.

    :param graph: dict mapping each node to a list of its neighbors
    """
    visited = set()

    def _dfs(node, parent):
        visited.add(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                if _dfs(neighbor, node):
                    return True
            elif neighbor != parent:
                return True
        return False

    for node in graph:
        if node not in visited:
            if _dfs(node, None):
                return True
    return False


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }

    print("DFS recursive from A:", dfs_recursive(graph, "A"))
    print("DFS iterative from A:", dfs_iterative(graph, "A"))
    print("Has cycle:", has_cycle(graph))

    acyclic_graph = {
        "A": ["B", "C"],
        "B": ["D"],
        "C": [],
        "D": [],
    }
    print("Acyclic graph has cycle:", has_cycle(acyclic_graph))
