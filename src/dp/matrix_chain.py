"""
Matrix Chain Multiplication
============================
Time Complexity:  O(n³)
Space Complexity: O(n²)

Given a chain of matrices A1 * A2 * ... * An, find the optimal
parenthesization that minimizes scalar multiplications.

The dimensions are given as a list p where matrix Ai has dimensions p[i-1] x p[i].
"""

from typing import List, Tuple
import sys


def matrix_chain_order(p: List[int]) -> Tuple[int, List[List[int]]]:
    """
    Compute the minimum number of scalar multiplications and the
    optimal split table (for reconstruction).

    Args:
        p: Dimension array of length n+1. Matrix i has dims p[i-1] x p[i].

    Returns:
        (min_cost, split_table)
        - min_cost:    Minimum total multiplications.
        - split_table: s[i][j] = optimal split index for chain A_i..A_j.

    Example:
        >>> p = [10, 30, 5, 60]
        >>> matrix_chain_order(p)[0]
        4500  # (A1 * A2) * A3 = 10*30*5 + 10*5*60 = 1500 + 3000
    """
    n = len(p) - 1  # number of matrices
    INF = sys.maxsize

    # dp[i][j] = min cost to multiply matrices i through j (1-indexed)
    dp = [[0] * (n + 1) for _ in range(n + 1)]
    s  = [[0] * (n + 1) for _ in range(n + 1)]

    # l = chain length
    for l in range(2, n + 1):
        for i in range(1, n - l + 2):
            j = i + l - 1
            dp[i][j] = INF
            for k in range(i, j):
                # Cost = cost(A_i..A_k) + cost(A_{k+1}..A_j) + cost of combining
                cost = dp[i][k] + dp[k + 1][j] + p[i - 1] * p[k] * p[j]
                if cost < dp[i][j]:
                    dp[i][j] = cost
                    s[i][j] = k

    return dp[1][n], s


def print_optimal_parens(s: List[List[int]], i: int, j: int) -> str:
    """
    Reconstruct the optimal parenthesization from the split table.

    Args:
        s: Split table from matrix_chain_order.
        i: Left bound (1-indexed).
        j: Right bound (1-indexed).

    Returns:
        String representation of optimal parenthesization.
    """
    if i == j:
        return f"A{i}"
    k = s[i][j]
    left  = print_optimal_parens(s, i, k)
    right = print_optimal_parens(s, k + 1, j)
    return f"({left} × {right})"


def matrix_chain_memoized(p: List[int]) -> int:
    """
    Top-down memoized version of matrix chain multiplication.
    Equivalent result to bottom-up, but uses recursion with memo table.

    Args:
        p: Dimension array.

    Returns:
        Minimum number of scalar multiplications.
    """
    n = len(p) - 1
    memo = {}

    def dp(i: int, j: int) -> int:
        if i == j:
            return 0
        if (i, j) in memo:
            return memo[(i, j)]
        result = sys.maxsize
        for k in range(i, j):
            cost = dp(i, k) + dp(k + 1, j) + p[i - 1] * p[k] * p[j]
            result = min(result, cost)
        memo[(i, j)] = result
        return result

    return dp(1, n)


def multiply_matrices(A: List[List[int]], B: List[List[int]]) -> List[List[int]]:
    """
    Multiply two matrices A (m x k) and B (k x n).
    Returns result matrix C (m x n).

    Time:  O(m * k * n)
    Space: O(m * n)
    """
    m = len(A)
    k = len(A[0])
    n = len(B[0])
    C = [[0] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            for l in range(k):
                C[i][j] += A[i][l] * B[l][j]
    return C


if __name__ == "__main__":
    # Example: 3 matrices with dimensions 10x30, 30x5, 5x60
    p = [10, 30, 5, 60]
    cost, s = matrix_chain_order(p)
    print(f"Min cost: {cost}")                         # 4500
    print(f"Parens:   {print_optimal_parens(s, 1, 3)}")  # (A1 × (A2 × A3)) or ((A1 × A2) × A3)

    # Larger example from CLRS textbook
    p2 = [30, 35, 15, 5, 10, 20, 25]
    cost2, s2 = matrix_chain_order(p2)
    print(f"CLRS example cost: {cost2}")  # 15125
    print(f"Parens: {print_optimal_parens(s2, 1, 6)}")

    memo_cost = matrix_chain_memoized(p)
    assert cost == memo_cost, "Memoized and bottom-up disagree"

    # Matrix multiplication
    A = [[1, 2], [3, 4]]
    B = [[5, 6], [7, 8]]
    C = multiply_matrices(A, B)
    print(f"A * B = {C}")  # [[19, 22], [43, 50]]
    print("All assertions passed.")
