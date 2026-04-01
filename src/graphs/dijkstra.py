"""
Dijkstra's Algorithm — Single-Source Shortest Path
===================================================
Time Complexity:  O((V + E) log V)  with binary heap
Space Complexity: O(V + E)

Works on weighted directed/undirected graphs with non-negative edge weights.
For negative weights, use Bellman-Ford.
"""

import heapq
from typing import Dict, List, Tuple, Optional


Graph = Dict[str, List[Tuple[str, float]]]


def dijkstra(graph: Graph, source: str) -> Dict[str, float]:
    """
    Compute shortest distances from source to all reachable vertices.

    Args:
        graph:  Adjacency list. graph[u] = [(v, weight), ...]
        source: Starting vertex label.

    Returns:
        Dictionary mapping vertex -> shortest distance from source.
        Unreachable vertices are absent from the dict.

    Example:
        >>> g = {'A': [('B', 1), ('C', 4)], 'B': [('C', 2), ('D', 5)],
        ...      'C': [('D', 1)], 'D': []}
        >>> dijkstra(g, 'A')
        {'A': 0, 'B': 1, 'C': 3, 'D': 4}
    """
    dist: Dict[str, float] = {source: 0.0}
    # Min-heap: (distance, vertex)
    heap: List[Tuple[float, str]] = [(0.0, source)]

    while heap:
        d, u = heapq.heappop(heap)

        # Lazy deletion: skip if we already found a shorter path
        if d > dist.get(u, float('inf')):
            continue

        for v, weight in graph.get(u, []):
            new_dist = d + weight
            if new_dist < dist.get(v, float('inf')):
                dist[v] = new_dist
                heapq.heappush(heap, (new_dist, v))

    return dist


def dijkstra_with_path(
    graph: Graph, source: str, target: str
) -> Tuple[float, List[str]]:
    """
    Shortest path from source to target, with path reconstruction.

    Args:
        graph:  Adjacency list.
        source: Start vertex.
        target: End vertex.

    Returns:
        (shortest_distance, path_as_list_of_vertices)
        Returns (inf, []) if no path exists.
    """
    dist: Dict[str, float] = {source: 0.0}
    prev: Dict[str, Optional[str]] = {source: None}
    heap: List[Tuple[float, str]] = [(0.0, source)]

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist.get(u, float('inf')):
            continue
        if u == target:
            break
        for v, weight in graph.get(u, []):
            new_dist = d + weight
            if new_dist < dist.get(v, float('inf')):
                dist[v] = new_dist
                prev[v] = u
                heapq.heappush(heap, (new_dist, v))

    if target not in dist:
        return float('inf'), []

    # Reconstruct path
    path: List[str] = []
    cur: Optional[str] = target
    while cur is not None:
        path.append(cur)
        cur = prev.get(cur)
    path.reverse()
    return dist[target], path


def dijkstra_grid(
    grid: List[List[int]], start: Tuple[int, int], end: Tuple[int, int]
) -> int:
    """
    Dijkstra on a 2D grid where grid[r][c] is the cost to enter cell (r, c).

    Args:
        grid:  2D list of non-negative costs.
        start: (row, col) source cell.
        end:   (row, col) destination cell.

    Returns:
        Minimum cost to travel from start to end.
        Returns -1 if unreachable.
    """
    rows, cols = len(grid), len(grid[0])
    dist = [[float('inf')] * cols for _ in range(rows)]
    sr, sc = start
    dist[sr][sc] = grid[sr][sc]
    heap: List[Tuple[float, int, int]] = [(grid[sr][sc], sr, sc)]

    while heap:
        cost, r, c = heapq.heappop(heap)
        if cost > dist[r][c]:
            continue
        if (r, c) == end:
            return int(cost)
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                new_cost = cost + grid[nr][nc]
                if new_cost < dist[nr][nc]:
                    dist[nr][nc] = new_cost
                    heapq.heappush(heap, (new_cost, nr, nc))
    return -1


if __name__ == "__main__":
    graph: Graph = {
        'A': [('B', 1), ('C', 4)],
        'B': [('C', 2), ('D', 5)],
        'C': [('D', 1)],
        'D': []
    }
    print("Distances:", dijkstra(graph, 'A'))
    # {'A': 0, 'B': 1, 'C': 3, 'D': 4}

    dist, path = dijkstra_with_path(graph, 'A', 'D')
    print(f"Shortest A->D: {dist}, Path: {path}")
    # 4, ['A', 'B', 'C', 'D']

    grid = [
        [1, 3, 1],
        [1, 5, 1],
        [4, 2, 1]
    ]
    print("Grid shortest path:", dijkstra_grid(grid, (0, 0), (2, 2)))  # 7
