"""
0/1 Knapsack Problem
====================
Time Complexity:  O(n * W)  where n = items, W = capacity
Space Complexity: O(n * W)  full DP table, or O(W) with rolling array

Classic DP problem: maximize total value of items in knapsack without
exceeding weight capacity. Each item can be taken at most once.
"""

from typing import List, Tuple


def knapsack_01(weights: List[int], values: List[int], capacity: int) -> int:
    """
    Solve the 0/1 Knapsack problem using bottom-up DP.

    DP recurrence:
        dp[i][w] = max value using items 0..i with weight limit w
        dp[i][w] = max(dp[i-1][w],              -- skip item i
                       dp[i-1][w-w_i] + v_i)    -- take item i (if w_i <= w)

    Args:
        weights:  List of item weights.
        values:   List of item values (same length as weights).
        capacity: Maximum weight the knapsack can hold.

    Returns:
        Maximum value achievable within capacity.

    Example:
        >>> knapsack_01([2, 3, 4, 5], [3, 4, 5, 6], 8)
        10
    """
    n = len(weights)
    # Full DP table: dp[i][w]
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        w_i = weights[i - 1]
        v_i = values[i - 1]
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]  # Don't take item i
            if w_i <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - w_i] + v_i)

    return dp[n][capacity]


def knapsack_01_optimized(weights: List[int], values: List[int], capacity: int) -> int:
    """
    Space-optimized 0/1 Knapsack using a single 1D DP array.

    Process weights in reverse to avoid using updated values from same row.

    Space: O(W)
    """
    dp = [0] * (capacity + 1)
    for w_i, v_i in zip(weights, values):
        for w in range(capacity, w_i - 1, -1):  # Iterate backwards!
            dp[w] = max(dp[w], dp[w - w_i] + v_i)
    return dp[capacity]


def knapsack_01_with_items(
    weights: List[int], values: List[int], capacity: int
) -> Tuple[int, List[int]]:
    """
    Solve 0/1 Knapsack and also reconstruct which items were selected.

    Returns:
        (max_value, list_of_selected_item_indices)
    """
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w_i = weights[i - 1]
        v_i = values[i - 1]
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]
            if w_i <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - w_i] + v_i)

    # Backtrack to find selected items
    selected = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected.append(i - 1)
            w -= weights[i - 1]
    selected.reverse()
    return dp[n][capacity], selected


def knapsack_unbounded(weights: List[int], values: List[int], capacity: int) -> int:
    """
    Unbounded Knapsack: each item can be taken unlimited times.

    DP recurrence:
        dp[w] = max(dp[w], dp[w - w_i] + v_i)  for all i where w_i <= w

    Time:  O(n * W)
    Space: O(W)
    """
    dp = [0] * (capacity + 1)
    for w in range(1, capacity + 1):
        for w_i, v_i in zip(weights, values):
            if w_i <= w:
                dp[w] = max(dp[w], dp[w - w_i] + v_i)
    return dp[capacity]


def fractional_knapsack(
    weights: List[float], values: List[float], capacity: float
) -> float:
    """
    Fractional Knapsack (Greedy — not DP, for comparison).
    Items can be taken fractionally. Optimal by greedy value/weight ratio.

    Time:  O(n log n)
    Space: O(n)
    """
    items = sorted(zip(values, weights), key=lambda x: x[0] / x[1], reverse=True)
    total = 0.0
    remaining = capacity
    for v, w in items:
        if remaining <= 0:
            break
        take = min(w, remaining)
        total += take * (v / w)
        remaining -= take
    return total


if __name__ == "__main__":
    weights = [2, 3, 4, 5]
    values  = [3, 4, 5, 6]
    cap = 8

    print("0/1 Knapsack:        ", knapsack_01(weights, values, cap))
    print("0/1 Optimized:       ", knapsack_01_optimized(weights, values, cap))
    val, items = knapsack_01_with_items(weights, values, cap)
    print(f"With items: val={val}, items={items}")
    print("Unbounded Knapsack:  ", knapsack_unbounded(weights, values, cap))
    print("Fractional Knapsack: ", fractional_knapsack(
        [float(w) for w in weights], [float(v) for v in values], float(cap)
    ))

    assert knapsack_01(weights, values, cap) == knapsack_01_optimized(weights, values, cap) == 10
    print("All assertions passed.")
