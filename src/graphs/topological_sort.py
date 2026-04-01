"""
Topological Sort
================
Time Complexity:  O(V + E)
Space Complexity: O(V)

Two implementations:
  1. Kahn's Algorithm (BFS-based, detects cycles)
  2. DFS-based (post-order finishing times)

Applications: dependency resolution, build systems, course scheduling.
"""

from collections import deque
from typing import Dict, List, Optional, Set


Graph = Dict[int, List[int]]


def topological_sort_kahn(graph: Graph) -> Optional[List[int]]:
    """
    Topological sort using Kahn's Algorithm (BFS + in-degree tracking).
    Also detects if a cycle exists (cycle → topological sort impossible).

    Args:
        graph: Directed graph as adjacency list.

    Returns:
        Topologically sorted list of nodes,
        or None if the graph contains a cycle.

    Example:
        >>> g = {0: [1, 2], 1: [3], 2: [3], 3: []}
        >>> topological_sort_kahn(g)
        [0, 1, 2, 3]  # or [0, 2, 1, 3]
    """
    # Compute in-degrees
    in_degree: Dict[int, int] = {node: 0 for node in graph}
    for node in graph:
        for neighbor in graph[node]:
            if neighbor not in in_degree:
                in_degree[neighbor] = 0
            in_degree[neighbor] += 1

    # Enqueue all zero-in-degree nodes
    queue = deque(node for node in in_degree if in_degree[node] == 0)
    result: List[int] = []

    while queue:
        node = queue.popleft()
        result.append(node)
        for neighbor in graph.get(node, []):
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    if len(result) != len(in_degree):
        return None  # Cycle detected
    return result


def topological_sort_dfs(graph: Graph) -> Optional[List[int]]:
    """
    Topological sort using DFS (reverse finishing time order).

    Args:
        graph: Directed graph as adjacency list.

    Returns:
        Topologically sorted list, or None if cycle detected.
    """
    WHITE, GRAY, BLACK = 0, 1, 2
    color: Dict[int, int] = {}
    for node in graph:
        color[node] = WHITE
        for neighbor in graph[node]:
            if neighbor not in color:
                color[neighbor] = WHITE

    result: List[int] = []
    has_cycle = [False]

    def dfs(node: int) -> None:
        if has_cycle[0]:
            return
        color[node] = GRAY
        for neighbor in graph.get(node, []):
            if color.get(neighbor, WHITE) == GRAY:
                has_cycle[0] = True
                return
            if color.get(neighbor, WHITE) == WHITE:
                dfs(neighbor)
        color[node] = BLACK
        result.append(node)

    for node in list(color.keys()):
        if color[node] == WHITE:
            dfs(node)

    if has_cycle[0]:
        return None
    return result[::-1]


def all_topological_sorts(graph: Graph) -> List[List[int]]:
    """
    Generate ALL valid topological orderings of a DAG.
    Only feasible for small graphs (exponential in worst case).

    Args:
        graph: DAG as adjacency list (must be acyclic).

    Returns:
        List of all valid topological orderings.
    """
    in_degree: Dict[int, int] = {node: 0 for node in graph}
    for node in graph:
        for neighbor in graph[node]:
            if neighbor not in in_degree:
                in_degree[neighbor] = 0
            in_degree[neighbor] += 1

    result: List[List[int]] = []
    path: List[int] = []
    visited: Set[int] = set()

    def backtrack() -> None:
        if len(path) == len(in_degree):
            result.append(path[:])
            return
        for node in sorted(in_degree.keys()):
            if in_degree[node] == 0 and node not in visited:
                visited.add(node)
                path.append(node)
                for neighbor in graph.get(node, []):
                    in_degree[neighbor] -= 1
                backtrack()
                visited.remove(node)
                path.pop()
                for neighbor in graph.get(node, []):
                    in_degree[neighbor] += 1

    backtrack()
    return result


def course_schedule(num_courses: int, prerequisites: List[tuple]) -> Optional[List[int]]:
    """
    Classic LeetCode-style course scheduling problem.
    Given prerequisites as (course, prereq) pairs, return a valid order.

    Args:
        num_courses:    Total number of courses (labeled 0..n-1).
        prerequisites:  List of (a, b) meaning b must come before a.

    Returns:
        Valid course order, or None if circular dependency exists.
    """
    graph: Graph = {i: [] for i in range(num_courses)}
    for course, prereq in prerequisites:
        graph[prereq].append(course)
    return topological_sort_kahn(graph)


if __name__ == "__main__":
    g: Graph = {
        5: [2, 0],
        4: [0, 1],
        2: [3],
        3: [1],
        0: [],
        1: []
    }
    print("Kahn's:  ", topological_sort_kahn(g))
    print("DFS:     ", topological_sort_dfs(g))

    # Cycle detection
    cyclic: Graph = {0: [1], 1: [2], 2: [0]}
    print("Cyclic → Kahn:", topological_sort_kahn(cyclic))  # None
    print("Cyclic → DFS: ", topological_sort_dfs(cyclic))   # None

    # Course schedule
    order = course_schedule(4, [(1, 0), (2, 0), (3, 1), (3, 2)])
    print("Course order:", order)

    # All topological sorts (small graph)
    small: Graph = {0: [1, 2], 1: [3], 2: [3], 3: []}
    print("All orderings:", all_topological_sorts(small))
