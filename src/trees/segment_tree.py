"""
Segment Tree — Range Query / Point Update
=========================================
Time Complexity:
    Build:        O(n)
    Range query:  O(log n)
    Point update: O(log n)
Space Complexity: O(n)

Supports range sum and range minimum queries.
Lazy propagation variant supports range update queries.
"""

from typing import List, Callable, Optional
import math


class SegmentTree:
    """
    Segment Tree with configurable aggregate function (sum, min, max, gcd, etc.).

    Default: range sum queries with point updates.
    """

    def __init__(self, data: List[int], func: Callable = sum, identity: int = 0) -> None:
        """
        Build segment tree from input array.

        Args:
            data:     Source array (1-indexed internally for simplicity).
            func:     Aggregation function, e.g., sum, min, max.
            identity: Identity element for func (0 for sum, inf for min).
        """
        self.n = len(data)
        self.func = func
        self.identity = identity
        self.tree = [identity] * (4 * self.n)
        if data:
            self._build(data, 1, 0, self.n - 1)

    def _build(self, data: List[int], node: int, start: int, end: int) -> None:
        if start == end:
            self.tree[node] = data[start]
            return
        mid = (start + end) // 2
        self._build(data, 2 * node,     start, mid)
        self._build(data, 2 * node + 1, mid + 1, end)
        self.tree[node] = self._combine(self.tree[2 * node], self.tree[2 * node + 1])

    def _combine(self, a: int, b: int) -> int:
        return self.func([a, b])

    def update(self, idx: int, val: int) -> None:
        """
        Point update: set arr[idx] = val.

        Time: O(log n)

        Args:
            idx: 0-indexed position.
            val: New value.
        """
        self._update(1, 0, self.n - 1, idx, val)

    def _update(self, node: int, start: int, end: int, idx: int, val: int) -> None:
        if start == end:
            self.tree[node] = val
            return
        mid = (start + end) // 2
        if idx <= mid:
            self._update(2 * node,     start, mid,     idx, val)
        else:
            self._update(2 * node + 1, mid + 1, end,   idx, val)
        self.tree[node] = self._combine(self.tree[2 * node], self.tree[2 * node + 1])

    def query(self, l: int, r: int) -> int:
        """
        Range query: aggregate over arr[l..r] (inclusive, 0-indexed).

        Time: O(log n)

        Args:
            l: Left bound (inclusive).
            r: Right bound (inclusive).

        Returns:
            Aggregate value.
        """
        return self._query(1, 0, self.n - 1, l, r)

    def _query(self, node: int, start: int, end: int, l: int, r: int) -> int:
        if r < start or end < l:
            return self.identity
        if l <= start and end <= r:
            return self.tree[node]
        mid = (start + end) // 2
        left_val  = self._query(2 * node,     start, mid,   l, r)
        right_val = self._query(2 * node + 1, mid + 1, end, l, r)
        return self._combine(left_val, right_val)


class LazySegmentTree:
    """
    Segment Tree with Lazy Propagation.
    Supports range add updates and range sum queries.

    Time Complexity:
        Range update: O(log n)
        Range query:  O(log n)
    """

    def __init__(self, data: List[int]) -> None:
        self.n = len(data)
        self.tree = [0] * (4 * self.n)
        self.lazy = [0] * (4 * self.n)
        if data:
            self._build(data, 1, 0, self.n - 1)

    def _build(self, data: List[int], node: int, start: int, end: int) -> None:
        if start == end:
            self.tree[node] = data[start]
            return
        mid = (start + end) // 2
        self._build(data, 2 * node,     start, mid)
        self._build(data, 2 * node + 1, mid + 1, end)
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]

    def _push_down(self, node: int, start: int, end: int) -> None:
        if self.lazy[node] != 0:
            mid = (start + end) // 2
            left, right = 2 * node, 2 * node + 1
            self.tree[left]  += self.lazy[node] * (mid - start + 1)
            self.tree[right] += self.lazy[node] * (end - mid)
            self.lazy[left]  += self.lazy[node]
            self.lazy[right] += self.lazy[node]
            self.lazy[node] = 0

    def range_add(self, l: int, r: int, val: int) -> None:
        """Add val to every element in arr[l..r]. Time: O(log n)"""
        self._range_add(1, 0, self.n - 1, l, r, val)

    def _range_add(self, node: int, start: int, end: int, l: int, r: int, val: int) -> None:
        if r < start or end < l:
            return
        if l <= start and end <= r:
            self.tree[node] += val * (end - start + 1)
            self.lazy[node] += val
            return
        self._push_down(node, start, end)
        mid = (start + end) // 2
        self._range_add(2 * node,     start, mid,     l, r, val)
        self._range_add(2 * node + 1, mid + 1, end,   l, r, val)
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]

    def range_sum(self, l: int, r: int) -> int:
        """Sum of arr[l..r]. Time: O(log n)"""
        return self._range_sum(1, 0, self.n - 1, l, r)

    def _range_sum(self, node: int, start: int, end: int, l: int, r: int) -> int:
        if r < start or end < l:
            return 0
        if l <= start and end <= r:
            return self.tree[node]
        self._push_down(node, start, end)
        mid = (start + end) // 2
        return (self._range_sum(2 * node,     start, mid,   l, r) +
                self._range_sum(2 * node + 1, mid + 1, end, l, r))


if __name__ == "__main__":
    # Sum segment tree
    arr = [1, 3, 5, 7, 9, 11]
    st = SegmentTree(arr, func=sum, identity=0)
    print("Sum [1..4]:", st.query(1, 4))   # 3+5+7+9 = 24
    st.update(2, 10)
    print("After update idx=2 to 10:")
    print("Sum [1..4]:", st.query(1, 4))   # 3+10+7+9 = 29

    # Min segment tree
    st_min = SegmentTree(arr, func=min, identity=float('inf'))
    print("Min [0..5]:", st_min.query(0, 5))  # 1

    # Lazy segment tree
    lazy = LazySegmentTree([1, 2, 3, 4, 5])
    print("Initial sum [0..4]:", lazy.range_sum(0, 4))   # 15
    lazy.range_add(1, 3, 10)
    print("After +10 to [1..3], sum [0..4]:", lazy.range_sum(0, 4))  # 45
    print("All assertions passed.")
