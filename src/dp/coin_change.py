"""
Coin Change Problems
====================
Classic DP problems used extensively in ACSL and competitive programming.

Problem 1: Minimum coins to make amount (O(n * amount))
Problem 2: Number of ways to make amount (O(n * amount))
"""

from typing import List


def coin_change_min(coins: List[int], amount: int) -> int:
    """
    Find the minimum number of coins to make exactly `amount`.

    DP recurrence:
        dp[0] = 0
        dp[a] = min(dp[a - c] + 1) for each coin c where c <= a

    Args:
        coins:  List of coin denominations.
        amount: Target amount.

    Returns:
        Minimum number of coins, or -1 if impossible.

    Example:
        >>> coin_change_min([1, 5, 6, 9], 11)
        2   # 5 + 6
    """
    INF = float('inf')
    dp = [INF] * (amount + 1)
    dp[0] = 0

    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and dp[a - c] + 1 < dp[a]:
                dp[a] = dp[a - c] + 1

    return dp[amount] if dp[amount] != INF else -1


def coin_change_ways(coins: List[int], amount: int) -> int:
    """
    Count the number of distinct ways to make `amount` using given coins.
    Coins can be reused (unbounded / complete knapsack variant).

    DP recurrence:
        dp[0] = 1  (one way to make 0: use no coins)
        dp[a] += dp[a - c] for each coin c where c <= a

    Args:
        coins:  List of coin denominations.
        amount: Target amount.

    Returns:
        Number of distinct combinations.

    Example:
        >>> coin_change_ways([1, 2, 5], 5)
        4   # {5}, {2,2,1}, {2,1,1,1}, {1,1,1,1,1}
    """
    dp = [0] * (amount + 1)
    dp[0] = 1

    for c in coins:
        for a in range(c, amount + 1):
            dp[a] += dp[a - c]

    return dp[amount]


def coin_change_permutations(coins: List[int], amount: int) -> int:
    """
    Count distinct ordered sequences (permutations) summing to amount.
    Unlike coin_change_ways, order matters: [1,2] != [2,1].

    DP recurrence (loop order swapped — target outer, coin inner):
        dp[a] += dp[a - c] for each coin c

    Example:
        >>> coin_change_permutations([1, 2], 3)
        3   # [1,1,1], [1,2], [2,1]
    """
    dp = [0] * (amount + 1)
    dp[0] = 1

    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] += dp[a - c]

    return dp[amount]


def coin_change_reconstruct(coins: List[int], amount: int) -> List[int]:
    """
    Reconstruct one valid combination of minimum coins.

    Returns:
        List of coin values used, or empty list if impossible.
    """
    INF = float('inf')
    dp    = [INF] * (amount + 1)
    used  = [-1]  * (amount + 1)
    dp[0] = 0

    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and dp[a - c] + 1 < dp[a]:
                dp[a] = dp[a - c] + 1
                used[a] = c

    if dp[amount] == INF:
        return []

    path = []
    cur = amount
    while cur > 0:
        path.append(used[cur])
        cur -= used[cur]
    return path


if __name__ == "__main__":
    coins = [1, 5, 6, 9]
    amount = 11
    print(f"Min coins:      {coin_change_min(coins, amount)}")       # 2
    print(f"Reconstruction: {coin_change_reconstruct(coins, amount)}")  # [5, 6]

    coins2 = [1, 2, 5]
    print(f"Ways to make 5: {coin_change_ways(coins2, 5)}")           # 4
    print(f"Perms to make 3: {coin_change_permutations([1, 2], 3)}")  # 3
    print(f"Impossible:     {coin_change_min([2], 3)}")               # -1

    assert coin_change_min([1, 5, 6, 9], 11) == 2
    assert coin_change_ways([1, 2, 5], 5) == 4
    print("All assertions passed.")
