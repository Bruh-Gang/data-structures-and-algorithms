"""
Radix Sort Implementation
=========================
Time Complexity:  O(nk)  — n elements, k = number of digits
Space Complexity: O(n + b) — b = base (default 10)

Radix Sort is a non-comparative sort. It outperforms O(n log n)
algorithms when k << log n (e.g., integers bounded by 10^6).
"""

from typing import List


def counting_sort_by_digit(arr: List[int], exp: int, base: int = 10) -> List[int]:
    """
    Stable counting sort on a specific digit position.

    Args:
        arr:  List of non-negative integers.
        exp:  The digit place value (1, 10, 100, ...).
        base: Number base (default 10).

    Returns:
        List sorted by the given digit position.
    """
    n = len(arr)
    output = [0] * n
    count  = [0] * base

    # Count occurrences of each digit at position `exp`
    for num in arr:
        digit = (num // exp) % base
        count[digit] += 1

    # Prefix sum to get positions
    for i in range(1, base):
        count[i] += count[i - 1]

    # Build output (iterate in reverse for stability)
    for i in range(n - 1, -1, -1):
        digit = (arr[i] // exp) % base
        output[count[digit] - 1] = arr[i]
        count[digit] -= 1

    return output


def radix_sort_lsd(arr: List[int]) -> List[int]:
    """
    Least Significant Digit (LSD) Radix Sort for non-negative integers.

    Process digits from least significant to most significant.

    Time:  O(nk) where k = number of digits in max element
    Space: O(n)

    Args:
        arr: List of non-negative integers.

    Returns:
        New sorted list.

    Example:
        >>> radix_sort_lsd([170, 45, 75, 90, 802, 24, 2, 66])
        [2, 24, 45, 66, 75, 90, 170, 802]
    """
    if not arr:
        return []
    result = arr[:]
    max_val = max(result)
    exp = 1
    while max_val // exp > 0:
        result = counting_sort_by_digit(result, exp)
        exp *= 10
    return result


def radix_sort_with_negatives(arr: List[int]) -> List[int]:
    """
    Radix Sort that handles negative integers by splitting,
    sorting, and recombining.

    Args:
        arr: List of integers (may include negatives).

    Returns:
        New sorted list.
    """
    if not arr:
        return []
    negatives = [-x for x in arr if x < 0]
    non_neg   = [x for x in arr if x >= 0]

    sorted_neg = radix_sort_lsd(negatives)
    sorted_pos = radix_sort_lsd(non_neg)

    # Negatives: reverse and negate
    return [-x for x in reversed(sorted_neg)] + sorted_pos


def radix_sort_base2(arr: List[int], bits: int = 32) -> List[int]:
    """
    Binary radix sort — processes one bit at a time.
    Useful for bit manipulation contests.

    Time:  O(n * bits)
    Space: O(n)

    Args:
        arr:  List of non-negative integers.
        bits: Number of bit positions to process.

    Returns:
        New sorted list.
    """
    result = arr[:]
    for bit in range(bits):
        zeros = [x for x in result if not (x >> bit & 1)]
        ones  = [x for x in result if (x >> bit & 1)]
        result = zeros + ones
    return result


if __name__ == "__main__":
    data = [170, 45, 75, 90, 802, 24, 2, 66]
    print("Original:", data)
    print("LSD:     ", radix_sort_lsd(data))
    assert radix_sort_lsd(data) == sorted(data)

    data2 = [-3, 1, -7, 4, 0, -1, 8]
    print("With negatives:", radix_sort_with_negatives(data2))
    assert radix_sort_with_negatives(data2) == sorted(data2)

    print("All assertions passed.")
