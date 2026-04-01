"""
BFS and DFS — Graph Traversal
==============================
Time Complexity:  O(V + E)
Space Complexity: O(V)

BFS: shortest path in unweighted graphs, level-order exploration
DFS: cycle detection, topological sort, connected components
"""

from collections import deque
from typing import Dict, List, Set, Optional, Tuple


Graph = Dict[int, List[int]]


def bfs(graph: Graph, start: int) -> List[int]:
    """
    Breadth-First Search traversal order.

    Args:
        graph: Adjacency list (node -> [neighbors]).
        start: Starting node.

    Returns:
        Nodes visited in BFS order.
    """
    visited: Set[int] = {start}
    queue   = deque([start])
    order: List[int] = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in sorted(graph.get(node, [])):  # sorted for deterministic output
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


def bfs_shortest_path(graph: Graph, start: int, end: int) -> Optional[List[int]]:
    """
    BFS shortest path (unweighted) from start to end.

    Returns:
        List of nodes forming the path, or None if no path exists.
    """
    if start == end:
        return [start]
    visited: Set[int] = {start}
    prev: Dict[int, Optional[int]] = {start: None}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                prev[neighbor] = node
                if neighbor == end:
                    # Reconstruct path
                    path = []
                    cur: Optional[int] = end
                    while cur is not None:
                        path.append(cur)
                        cur = prev[cur]
                    return path[::-1]
                queue.append(neighbor)
    return None


def dfs_iterative(graph: Graph, start: int) -> List[int]:
    """
    Iterative DFS traversal (avoids Python recursion limit).

    Args:
        graph: Adjacency list.
        start: Starting node.

    Returns:
        Nodes visited in DFS order.
    """
    visited: Set[int] = set()
    stack = [start]
    order: List[int] = []

    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        # Push neighbors in reverse order to process them in order
        for neighbor in reversed(sorted(graph.get(node, []))):
            if neighbor not in visited:
                stack.append(neighbor)
    return order


def dfs_recursive(graph: Graph, start: int, visited: Optional[Set[int]] = None) -> List[int]:
    """
    Recursive DFS traversal.

    Args:
        graph:   Adjacency list.
        start:   Current node.
        visited: Set of visited nodes (maintained across recursive calls).

    Returns:
        Nodes in DFS order.
    """
    if visited is None:
        visited = set()
    visited.add(start)
    order = [start]
    for neighbor in sorted(graph.get(start, [])):
        if neighbor not in visited:
            order.extend(dfs_recursive(graph, neighbor, visited))
    return order


def has_cycle_undirected(graph: Graph) -> bool:
    """
    Detect cycle in an undirected graph using DFS.

    Returns True if a cycle exists.
    """
    visited: Set[int] = set()

    def dfs(node: int, parent: int) -> bool:
        visited.add(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                if dfs(neighbor, node):
                    return True
            elif neighbor != parent:
                return True  # Back edge
        return False

    for node in graph:
        if node not in visited:
            if dfs(node, -1):
                return True
    return False


def has_cycle_directed(graph: Graph) -> bool:
    """
    Detect cycle in a directed graph using DFS (coloring: white/gray/black).

    Returns True if a cycle exists.
    """
    WHITE, GRAY, BLACK = 0, 1, 2
    color: Dict[int, int] = {node: WHITE for node in graph}

    def dfs(node: int) -> bool:
        color[node] = GRAY
        for neighbor in graph.get(node, []):
            if color.get(neighbor, WHITE) == GRAY:
                return True
            if color.get(neighbor, WHITE) == WHITE:
                if dfs(neighbor):
                    return True
        color[node] = BLACK
        return False

    for node in graph:
        if color[node] == WHITE:
            if dfs(node):
                return True
    return False


def connected_components(graph: Graph) -> List[List[int]]:
    """
    Find all connected components in an undirected graph.

    Returns:
        List of components, each a list of nodes.
    """
    visited: Set[int] = set()
    components: List[List[int]] = []

    for node in sorted(graph.keys()):
        if node not in visited:
            component = dfs_recursive(graph, node, visited)
            components.append(component)
    return components


if __name__ == "__main__":
    g: Graph = {
        0: [1, 2],
        1: [0, 3, 4],
        2: [0, 5],
        3: [1],
        4: [1],
        5: [2]
    }
    print("BFS:", bfs(g, 0))           # [0, 1, 2, 3, 4, 5]
    print("DFS:", dfs_iterative(g, 0)) # [0, 1, 3, 4, 2, 5]
    print("Shortest path 0->5:", bfs_shortest_path(g, 0, 5))  # [0, 2, 5]
    print("Cycle (undirected):", has_cycle_undirected(g))       # True (0-1-3-4-1)

    dag: Graph = {0: [1], 1: [2], 2: [3], 3: []}
    print("DAG has cycle:", has_cycle_directed(dag))  # False

    # Disconnected graph
    disc: Graph = {1: [2], 2: [1], 3: [4], 4: [3], 5: []}
    print("Components:", connected_components(disc))
