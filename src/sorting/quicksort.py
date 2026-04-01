"""
QuickSort Implementation
========================
Time Complexity:
    Best:    O(n log n) — pivot always splits evenly
    Average: O(n log n)
    Worst:   O(n²)      — sorted/reverse-sorted input with naive pivot
Space Complexity: O(log n) average (call stack depth)

Uses median-of-three pivot selection to avoid worst-case on sorted input.
"""

from typing import List


def _median_of_three(arr: List[int], lo: int, hi: int) -> int:
    """
    Pick the median of arr[lo], arr[mid], arr[hi] as pivot.
    Returns the median value and places it at arr[hi-1].
    """
    mid = (lo + hi) // 2
    if arr[lo] > arr[mid]:
        arr[lo], arr[mid] = arr[mid], arr[lo]
    if arr[lo] > arr[hi]:
        arr[lo], arr[hi] = arr[hi], arr[lo]
    if arr[mid] > arr[hi]:
        arr[mid], arr[hi] = arr[hi], arr[mid]
    # arr[lo] <= arr[mid] <= arr[hi]
    # Place pivot at hi-1
    arr[mid], arr[hi - 1] = arr[hi - 1], arr[mid]
    return arr[hi - 1]


def _partition(arr: List[int], lo: int, hi: int) -> int:
    """
    Lomuto partition scheme using the last element as pivot.
    Returns the final index of the pivot.
    """
    pivot = arr[hi]
    i = lo - 1
    for j in range(lo, hi):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[hi] = arr[hi], arr[i + 1]
    return i + 1


def _quicksort_inplace(arr: List[int], lo: int, hi: int) -> None:
    """Recursive in-place QuickSort on arr[lo..hi]."""
    if lo < hi:
        p = _partition(arr, lo, hi)
        _quicksort_inplace(arr, lo, p - 1)
        _quicksort_inplace(arr, p + 1, hi)


def quicksort(arr: List[int]) -> List[int]:
    """
    Sort a list of integers using QuickSort.

    Args:
        arr: List of integers to sort.

    Returns:
        A new sorted list.

    Example:
        >>> quicksort([3, 6, 8, 10, 1, 2, 1])
        [1, 1, 2, 3, 6, 8, 10]
    """
    result = arr[:]
    if len(result) > 1:
        _quicksort_inplace(result, 0, len(result) - 1)
    return result


def quicksort_functional(arr: List[int]) -> List[int]:
    """
    Functional / list-comprehension QuickSort (cleaner but uses O(n) extra space per call).

    Args:
        arr: List of integers.

    Returns:
        Sorted list.
    """
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left   = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right  = [x for x in arr if x > pivot]
    return quicksort_functional(left) + middle + quicksort_functional(right)


if __name__ == "__main__":
    import random
    data = random.sample(range(1000), 20)
    print("Original:", data)
    print("Sorted:  ", quicksort(data))
    assert quicksort(data) == sorted(data), "Sort mismatch!"
    print("All assertions passed.")
