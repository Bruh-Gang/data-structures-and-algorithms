"""
Longest Common Subsequence (LCS)
=================================
Time Complexity:  O(m * n)
Space Complexity: O(m * n) full table, O(min(m,n)) optimized

LCS is foundational for diff tools, bioinformatics sequence alignment,
and version control (git diff uses a variant).
"""

from typing import List


def lcs_length(s1: str, s2: str) -> int:
    """
    Return the length of the Longest Common Subsequence of s1 and s2.

    DP recurrence:
        dp[i][j] = LCS(s1[0..i-1], s2[0..j-1])
        if s1[i-1] == s2[j-1]: dp[i][j] = dp[i-1][j-1] + 1
        else:                   dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    Args:
        s1, s2: Input strings.

    Returns:
        Length of LCS.

    Example:
        >>> lcs_length("ABCBDAB", "BDCAB")
        4   # LCS = "BCAB" or "BDAB"
    """
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp[m][n]


def lcs_string(s1: str, s2: str) -> str:
    """
    Reconstruct the actual LCS string (not just its length).

    Returns:
        One valid LCS string.
    """
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # Backtrack
    result = []
    i, j = m, n
    while i > 0 and j > 0:
        if s1[i - 1] == s2[j - 1]:
            result.append(s1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] > dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    return ''.join(reversed(result))


def lcs_space_optimized(s1: str, s2: str) -> int:
    """
    LCS using only O(n) space via two-row rolling array.
    """
    m, n = len(s1), len(s2)
    if n > m:
        s1, s2 = s2, s1
        m, n = n, m

    prev = [0] * (n + 1)
    curr = [0] * (n + 1)

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                curr[j] = prev[j - 1] + 1
            else:
                curr[j] = max(prev[j], curr[j - 1])
        prev, curr = curr, [0] * (n + 1)

    return prev[n]


def longest_increasing_subsequence(nums: List[int]) -> int:
    """
    Longest Increasing Subsequence (LIS) — closely related to LCS.
    Can be solved via LCS(nums, sorted(nums)).

    Uses patience sorting for O(n log n) solution.

    Args:
        nums: List of integers.

    Returns:
        Length of longest strictly increasing subsequence.
    """
    import bisect
    tails: List[int] = []
    for num in nums:
        pos = bisect.bisect_left(tails, num)
        if pos == len(tails):
            tails.append(num)
        else:
            tails[pos] = num
    return len(tails)


def edit_distance(s1: str, s2: str) -> int:
    """
    Levenshtein Edit Distance (related: minimum edits to convert s1 → s2).
    Operations: insert, delete, substitute (each cost 1).

    DP recurrence:
        dp[i][j] = edit_distance(s1[0..i], s2[0..j])
        if s1[i] == s2[j]: dp[i][j] = dp[i-1][j-1]
        else: dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])

    Time:  O(m * n)
    Space: O(m * n)
    """
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])
    return dp[m][n]


if __name__ == "__main__":
    s1, s2 = "ABCBDAB", "BDCAB"
    print(f"LCS length:     {lcs_length(s1, s2)}")     # 4
    print(f"LCS string:     {lcs_string(s1, s2)}")     # BCAB or BDAB
    print(f"Space optimized:{lcs_space_optimized(s1, s2)}")

    nums = [10, 9, 2, 5, 3, 7, 101, 18]
    print(f"LIS length:     {longest_increasing_subsequence(nums)}")  # 4

    print(f"Edit dist:      {edit_distance('kitten', 'sitting')}")    # 3

    assert lcs_length(s1, s2) == lcs_space_optimized(s1, s2) == 4
    print("All assertions passed.")
