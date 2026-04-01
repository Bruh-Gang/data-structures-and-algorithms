"""
HeapSort Implementation
=======================
Time Complexity:
    Best / Average / Worst: O(n log n)
Space Complexity: O(1)  — in-place sort using a max-heap

HeapSort is in-place and has guaranteed O(n log n) worst-case,
but is not stable and has poor cache performance vs MergeSort/QuickSort.
"""

from typing import List


def _heapify(arr: List[int], n: int, i: int) -> None:
    """
    Maintain max-heap property at index i for a heap of size n.
    Uses iterative approach to avoid recursion overhead.

    Args:
        arr: The array representing the heap.
        n:   Size of the heap.
        i:   Index to heapify from.
    """
    while True:
        largest = i
        left    = 2 * i + 1
        right   = 2 * i + 2

        if left < n and arr[left] > arr[largest]:
            largest = left
        if right < n and arr[right] > arr[largest]:
            largest = right

        if largest == i:
            break

        arr[i], arr[largest] = arr[largest], arr[i]
        i = largest


def build_max_heap(arr: List[int]) -> None:
    """
    Convert an arbitrary array into a max-heap in-place.
    Start from the last non-leaf node and heapify downward.

    Time: O(n)  — non-obvious but provable via geometric series

    Args:
        arr: Array to heapify in-place.
    """
    n = len(arr)
    # Last non-leaf is at index (n // 2 - 1)
    for i in range(n // 2 - 1, -1, -1):
        _heapify(arr, n, i)


def heapsort(arr: List[int]) -> List[int]:
    """
    Sort a list of integers using HeapSort.

    Algorithm:
        1. Build a max-heap from the input array.
        2. Repeatedly extract the max (root) and restore heap property.

    Args:
        arr: List of integers to sort.

    Returns:
        New sorted list.

    Example:
        >>> heapsort([12, 11, 13, 5, 6, 7])
        [5, 6, 7, 11, 12, 13]
    """
    result = arr[:]
    n = len(result)

    # Phase 1: Build max-heap — O(n)
    build_max_heap(result)

    # Phase 2: Extract elements one by one — O(n log n)
    for i in range(n - 1, 0, -1):
        # Move current root (max) to end
        result[0], result[i] = result[i], result[0]
        # Restore heap property on reduced heap
        _heapify(result, i, 0)

    return result


class MinHeap:
    """
    A min-heap priority queue implementation.
    Used in Dijkstra's algorithm and K-th smallest problems.

    Operations:
        push:    O(log n)
        pop_min: O(log n)
        peek:    O(1)
    """

    def __init__(self) -> None:
        self._data: List[int] = []

    def push(self, val: int) -> None:
        self._data.append(val)
        self._sift_up(len(self._data) - 1)

    def pop_min(self) -> int:
        if not self._data:
            raise IndexError("Heap is empty")
        self._data[0], self._data[-1] = self._data[-1], self._data[0]
        val = self._data.pop()
        if self._data:
            self._sift_down(0)
        return val

    def peek(self) -> int:
        if not self._data:
            raise IndexError("Heap is empty")
        return self._data[0]

    def _sift_up(self, i: int) -> None:
        while i > 0:
            parent = (i - 1) // 2
            if self._data[i] < self._data[parent]:
                self._data[i], self._data[parent] = self._data[parent], self._data[i]
                i = parent
            else:
                break

    def _sift_down(self, i: int) -> None:
        n = len(self._data)
        while True:
            smallest = i
            left  = 2 * i + 1
            right = 2 * i + 2
            if left  < n and self._data[left]  < self._data[smallest]:
                smallest = left
            if right < n and self._data[right] < self._data[smallest]:
                smallest = right
            if smallest == i:
                break
            self._data[i], self._data[smallest] = self._data[smallest], self._data[i]
            i = smallest

    def __len__(self) -> int:
        return len(self._data)


if __name__ == "__main__":
    data = [12, 11, 13, 5, 6, 7]
    print("Original:", data)
    print("Sorted:  ", heapsort(data))
    assert heapsort(data) == sorted(data)

    heap = MinHeap()
    for v in [5, 3, 8, 1, 2]:
        heap.push(v)
    extracted = [heap.pop_min() for _ in range(5)]
    print("MinHeap extraction:", extracted)  # [1, 2, 3, 5, 8]
    assert extracted == sorted([5, 3, 8, 1, 2])
    print("All assertions passed.")
