"""
MergeSort Implementation
========================
Time Complexity:
    Best / Average / Worst: O(n log n)  — always divides in half
Space Complexity: O(n)  — auxiliary array for merging

MergeSort is stable (preserves order of equal elements).
Preferred over QuickSort when stability is required.
"""

from typing import List


def _merge(left: List[int], right: List[int]) -> List[int]:
    """
    Merge two sorted lists into one sorted list.

    Args:
        left:  Sorted left half.
        right: Sorted right half.

    Returns:
        Merged sorted list.
    """
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:   # <= preserves stability
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def mergesort(arr: List[int]) -> List[int]:
    """
    Sort a list of integers using MergeSort (recursive top-down).

    Args:
        arr: Unsorted list of integers.

    Returns:
        New sorted list.

    Example:
        >>> mergesort([38, 27, 43, 3, 9, 82, 10])
        [3, 9, 10, 27, 38, 43, 82]
    """
    if len(arr) <= 1:
        return arr[:]
    mid = len(arr) // 2
    left  = mergesort(arr[:mid])
    right = mergesort(arr[mid:])
    return _merge(left, right)


def mergesort_bottomup(arr: List[int]) -> List[int]:
    """
    Iterative bottom-up MergeSort — avoids recursion stack overhead.
    Useful when the input size is very large or recursion depth is a concern.

    Time:  O(n log n)
    Space: O(n)

    Args:
        arr: Unsorted list of integers.

    Returns:
        New sorted list.
    """
    n = len(arr)
    result = arr[:]
    width = 1
    while width < n:
        for lo in range(0, n, 2 * width):
            mid = min(lo + width, n)
            hi  = min(lo + 2 * width, n)
            merged = _merge(result[lo:mid], result[mid:hi])
            result[lo:hi] = merged
        width *= 2
    return result


def merge_k_sorted(lists: List[List[int]]) -> List[int]:
    """
    Merge K sorted lists into one sorted list.
    Uses divide-and-conquer merge strategy.

    Time:  O(n log k) where n = total elements, k = number of lists
    Space: O(n)

    Args:
        lists: A list of sorted integer lists.

    Returns:
        Single merged sorted list.
    """
    if not lists:
        return []
    while len(lists) > 1:
        merged = []
        for i in range(0, len(lists), 2):
            if i + 1 < len(lists):
                merged.append(_merge(lists[i], lists[i + 1]))
            else:
                merged.append(lists[i])
        lists = merged
    return lists[0]


if __name__ == "__main__":
    data = [38, 27, 43, 3, 9, 82, 10]
    print("Original:    ", data)
    print("Top-down:    ", mergesort(data))
    print("Bottom-up:   ", mergesort_bottomup(data))
    assert mergesort(data) == sorted(data)
    assert mergesort_bottomup(data) == sorted(data)

    k_lists = [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
    print("Merge-K:     ", merge_k_sorted(k_lists))
    print("All assertions passed.")
