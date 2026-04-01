"""
Union-Find (Disjoint Set Union)
================================
Time Complexity (amortized):
    find:  O(α(n)) ≈ O(1)  — inverse Ackermann function
    union: O(α(n)) ≈ O(1)
Space Complexity: O(n)

Uses path compression + union by rank for optimal performance.
Applications: cycle detection, Kruskal's MST, dynamic connectivity.
"""

from typing import List, Optional


class UnionFind:
    """
    Disjoint Set Union with path compression and union by rank.
    Supports integer elements in range [0, n-1].
    """

    def __init__(self, n: int) -> None:
        """
        Initialize n singleton sets.

        Args:
            n: Number of elements (labeled 0 to n-1).
        """
        self.parent: List[int] = list(range(n))
        self.rank:   List[int] = [0] * n
        self.size:   List[int] = [1] * n
        self.num_components: int = n

    def find(self, x: int) -> int:
        """
        Find the root/representative of x's set.
        Path compression: flatten tree to nearly constant depth.

        Args:
            x: Element to find.

        Returns:
            Root of x's component.
        """
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # Path compression
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        """
        Merge the sets containing x and y.
        Uses union by rank to keep tree shallow.

        Args:
            x, y: Elements to union.

        Returns:
            True if they were in different sets (successful merge).
            False if they were already in the same set.
        """
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False  # Already in same set

        # Union by rank: attach smaller rank tree under larger rank
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        self.size[rx] += self.size[ry]
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1

        self.num_components -= 1
        return True

    def connected(self, x: int, y: int) -> bool:
        """Return True if x and y are in the same set."""
        return self.find(x) == self.find(y)

    def component_size(self, x: int) -> int:
        """Return size of the component containing x."""
        return self.size[self.find(x)]


class UnionFindLabeled:
    """
    Union-Find for arbitrary hashable labels (strings, tuples, etc.).
    Internally maps labels to integer indices.
    """

    def __init__(self) -> None:
        self._index = {}
        self._parent = []
        self._rank = []
        self._size = []
        self.num_components = 0

    def add(self, x) -> int:
        """Add a new element. Returns its index."""
        if x in self._index:
            return self._index[x]
        idx = len(self._parent)
        self._index[x] = idx
        self._parent.append(idx)
        self._rank.append(0)
        self._size.append(1)
        self.num_components += 1
        return idx

    def find(self, x) -> int:
        i = self._index[x]
        return self._find_by_idx(i)

    def _find_by_idx(self, i: int) -> int:
        if self._parent[i] != i:
            self._parent[i] = self._find_by_idx(self._parent[i])
        return self._parent[i]

    def union(self, x, y) -> bool:
        self.add(x); self.add(y)
        rx = self._find_by_idx(self._index[x])
        ry = self._find_by_idx(self._index[y])
        if rx == ry:
            return False
        if self._rank[rx] < self._rank[ry]:
            rx, ry = ry, rx
        self._parent[ry] = rx
        self._size[rx] += self._size[ry]
        if self._rank[rx] == self._rank[ry]:
            self._rank[rx] += 1
        self.num_components -= 1
        return True

    def connected(self, x, y) -> bool:
        return self.find(x) == self.find(y)


def kruskal_mst(n: int, edges: List[tuple]) -> List[tuple]:
    """
    Kruskal's Minimum Spanning Tree using Union-Find.

    Args:
        n:     Number of vertices (0-indexed).
        edges: List of (weight, u, v) tuples.

    Returns:
        List of (weight, u, v) edges in the MST.
    """
    edges = sorted(edges)  # Sort by weight
    uf = UnionFind(n)
    mst = []
    total = 0
    for weight, u, v in edges:
        if uf.union(u, v):
            mst.append((weight, u, v))
            total += weight
            if len(mst) == n - 1:
                break
    return mst


if __name__ == "__main__":
    uf = UnionFind(6)
    uf.union(0, 1)
    uf.union(1, 2)
    uf.union(3, 4)
    print("0-2 connected:", uf.connected(0, 2))   # True
    print("0-3 connected:", uf.connected(0, 3))   # False
    print("Components:", uf.num_components)        # 3

    # MST
    edges = [(1, 0, 1), (3, 0, 2), (2, 1, 2), (4, 1, 3), (5, 2, 3)]
    mst = kruskal_mst(4, edges)
    print("MST:", mst)  # [(1, 0, 1), (2, 1, 2), (4, 1, 3)]

    # Labeled
    ufl = UnionFindLabeled()
    for city in ['NYC', 'LA', 'Chicago', 'Boston']:
        ufl.add(city)
    ufl.union('NYC', 'Boston')
    print("NYC-Boston connected:", ufl.connected('NYC', 'Boston'))   # True
    print("NYC-LA connected:", ufl.connected('NYC', 'LA'))           # False
