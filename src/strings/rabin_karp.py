"""
Rabin-Karp Rolling Hash String Search
======================================
Time Complexity:
    Average: O(n + m)
    Worst:   O(nm) — hash collisions
Space Complexity: O(1)

Uses polynomial rolling hash to compare substrings efficiently.
Excellent for multi-pattern search (search for k patterns in O(n + mk) average).
"""

from typing import List


BASE  = 31       # Base for polynomial hash (use prime close to alphabet size)
MOD   = 10**9 + 7  # Large prime modulus to reduce collisions


def _hash(s: str, start: int, length: int) -> int:
    """Compute polynomial hash of s[start:start+length]."""
    h = 0
    for i in range(length):
        h = (h * BASE + ord(s[start + i]) - ord('a') + 1) % MOD
    return h


def _power(base: int, exp: int, mod: int) -> int:
    """Compute base^exp % mod using fast exponentiation."""
    result = 1
    base %= mod
    while exp > 0:
        if exp & 1:
            result = result * base % mod
        base = base * base % mod
        exp >>= 1
    return result


def rabin_karp_search(text: str, pattern: str) -> List[int]:
    """
    Find all occurrences of pattern in text using Rabin-Karp rolling hash.

    Args:
        text:    The text to search in.
        pattern: The pattern to find.

    Returns:
        List of starting indices where pattern occurs.

    Example:
        >>> rabin_karp_search("GEEKS FOR GEEKS", "GEEKS")
        [0, 10]
    """
    n, m = len(text), len(pattern)
    if m > n:
        return []

    pattern_hash = _hash(pattern, 0, m)
    # h = BASE^(m-1) % MOD (the "leading digit" coefficient)
    h = _power(BASE, m - 1, MOD)

    # Compute hash of first window
    window_hash = 0
    for i in range(m):
        window_hash = (window_hash * BASE + ord(text[i]) - ord('a') + 1) % MOD

    occurrences = []

    for i in range(n - m + 1):
        if window_hash == pattern_hash:
            # Verify character by character (avoid spurious hits from collisions)
            if text[i:i + m] == pattern:
                occurrences.append(i)

        # Roll the hash: remove leading character, add next character
        if i < n - m:
            window_hash = (window_hash - (ord(text[i]) - ord('a') + 1) * h) % MOD
            window_hash = (window_hash * BASE + ord(text[i + m]) - ord('a') + 1) % MOD
            window_hash = (window_hash + MOD) % MOD  # Ensure non-negative

    return occurrences


def rabin_karp_multi_pattern(text: str, patterns: List[str]) -> dict:
    """
    Search for multiple patterns simultaneously.
    Average time: O(n + sum of |pattern|)

    Args:
        text:     The text to search in.
        patterns: List of patterns to search for.

    Returns:
        Dict mapping each pattern to its list of starting indices.
    """
    pattern_hashes = {}
    for p in patterns:
        h = _hash(p, 0, len(p))
        if h not in pattern_hashes:
            pattern_hashes[h] = []
        pattern_hashes[h].append(p)

    results = {p: [] for p in patterns}

    # Group patterns by length for efficient windowing
    by_length = {}
    for p in patterns:
        by_length.setdefault(len(p), []).append(p)

    for m, pats in by_length.items():
        if m > len(text):
            continue
        pat_set = {(_hash(p, 0, m), p) for p in pats}
        h = _power(BASE, m - 1, MOD)
        window_hash = 0
        for i in range(m):
            window_hash = (window_hash * BASE + ord(text[i]) - ord('a') + 1) % MOD

        for i in range(len(text) - m + 1):
            for ph, p in pat_set:
                if window_hash == ph and text[i:i + m] == p:
                    results[p].append(i)
            if i < len(text) - m:
                window_hash = (window_hash - (ord(text[i]) - ord('a') + 1) * h) % MOD
                window_hash = (window_hash * BASE + ord(text[i + m]) - ord('a') + 1) % MOD
                window_hash = (window_hash + MOD) % MOD

    return results


def longest_repeated_substring(s: str) -> str:
    """
    Find the longest repeated substring using binary search + Rabin-Karp.

    Time: O(n log n) average
    """
    def search(length: int) -> str:
        if length == 0:
            return ""
        seen = set()
        for i in range(len(s) - length + 1):
            sub = s[i:i + length]
            if sub in seen:
                return sub
            seen.add(sub)
        return ""

    lo, hi = 0, len(s)
    result = ""
    while lo <= hi:
        mid = (lo + hi) // 2
        candidate = search(mid)
        if candidate:
            result = candidate
            lo = mid + 1
        else:
            hi = mid - 1
    return result


if __name__ == "__main__":
    text = "geeksforgeeksabcgeeks"
    pat  = "geeks"
    print(f"Occurrences of '{pat}':", rabin_karp_search(text, pat))

    text2 = "abcabcabc"
    patterns = ["abc", "bca", "xyz"]
    print("Multi-pattern:", rabin_karp_multi_pattern(text2, patterns))

    s = "banana"
    print(f"Longest repeated substring of '{s}':", longest_repeated_substring(s))  # 'an' or 'ana'

    # Verify against naive search
    def naive(t, p):
        return [i for i in range(len(t) - len(p) + 1) if t[i:i+len(p)] == p]

    assert rabin_karp_search("GEEKSFORGEEKS", "GEEKS") == naive("GEEKSFORGEEKS", "GEEKS")
    print("All assertions passed.")
