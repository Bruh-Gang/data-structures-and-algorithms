"""
Knuth-Morris-Pratt (KMP) String Search
=======================================
Time Complexity:  O(n + m)  — n = text length, m = pattern length
Space Complexity: O(m)      — for the failure function array

KMP avoids redundant character comparisons by precomputing the failure function
(also called LPS: Longest Proper Prefix which is also Suffix).
"""

from typing import List


def build_lps(pattern: str) -> List[int]:
    """
    Build the Longest Proper Prefix-Suffix (LPS / failure function) array.

    lps[i] = length of longest proper prefix of pattern[0..i] that is also a suffix.

    Args:
        pattern: The pattern string.

    Returns:
        LPS array of the same length as pattern.

    Example:
        build_lps("AAACAAAA") -> [0, 1, 2, 0, 1, 2, 3, 3]
    """
    m = len(pattern)
    lps = [0] * m
    length = 0  # Length of previous longest prefix-suffix
    i = 1

    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
                # Do not increment i here
            else:
                lps[i] = 0
                i += 1
    return lps


def kmp_search(text: str, pattern: str) -> List[int]:
    """
    Find all occurrences of pattern in text using KMP algorithm.

    Args:
        text:    The string to search in.
        pattern: The pattern to search for.

    Returns:
        List of starting indices (0-indexed) where pattern occurs.

    Example:
        >>> kmp_search("AABAACAADAABAABA", "AABA")
        [0, 9, 12]
    """
    n, m = len(text), len(pattern)
    if m == 0:
        return []
    if m > n:
        return []

    lps = build_lps(pattern)
    occurrences = []

    i = j = 0  # i = text pointer, j = pattern pointer
    while i < n:
        if text[i] == pattern[j]:
            i += 1
            j += 1
        if j == m:
            # Pattern found at index i - j
            occurrences.append(i - j)
            j = lps[j - 1]
        elif i < n and text[i] != pattern[j]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return occurrences


def kmp_count(text: str, pattern: str) -> int:
    """Return the number of times pattern occurs in text (overlapping counted)."""
    return len(kmp_search(text, pattern))


def z_function(s: str) -> List[int]:
    """
    Z-function: z[i] = length of the longest substring starting from s[i]
    that is also a prefix of s.

    Equivalent power to KMP but conceptually different.
    Time: O(n)

    Example:
        z_function("aabxaa") -> [6, 1, 0, 0, 2, 1]
    """
    n = len(s)
    z = [0] * n
    z[0] = n
    l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    return z


def z_search(text: str, pattern: str) -> List[int]:
    """
    Find all occurrences of pattern in text using Z-function.
    Construct s = pattern + '#' + text, compute Z, find positions where z[i] >= len(pattern).
    """
    m = len(pattern)
    combined = pattern + '#' + text
    z = z_function(combined)
    return [i - m - 1 for i in range(m + 1, len(combined)) if z[i] >= m]


if __name__ == "__main__":
    text = "AABAACAADAABAABA"
    pat  = "AABA"
    print(f"KMP search:    {kmp_search(text, pat)}")    # [0, 9, 12]
    print(f"Z search:      {z_search(text, pat)}")      # [0, 9, 12]
    print(f"Count:         {kmp_count(text, pat)}")     # 3
    print(f"LPS of AABA:   {build_lps(pat)}")           # [0, 1, 0, 1]
    print(f"Z of 'aabxaa': {z_function('aabxaa')}")    # [6, 1, 0, 0, 2, 1]

    assert kmp_search(text, pat) == z_search(text, pat)
    print("All assertions passed.")
