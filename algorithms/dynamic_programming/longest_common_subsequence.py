"""Longest common subsequence (LCS) via bottom-up dynamic programming.

Builds a table where ``table[i][j]`` holds the length of the longest common
subsequence of ``a[:i]`` and ``b[:j]``, then walks the table backward from
``table[len(a)][len(b)]`` to recover one such subsequence.

Time complexity: O(len(a) * len(b)), for filling the DP table, plus
O(len(a) + len(b)) to walk it back, which does not change the overall
bound.
Auxiliary space complexity: O(len(a) * len(b)), for the DP table.
"""
from typing import Sequence, TypeVar

T = TypeVar("T")


def longest_common_subsequence(a: Sequence[T], b: Sequence[T]) -> list[T]:
    """Return one longest common subsequence of ``a`` and ``b``.

    A subsequence preserves relative order but need not be contiguous. If
    multiple longest common subsequences exist, one of them is returned;
    which one depends on tie-breaking while walking the completed table
    backward to reconstruct the subsequence.

    Args:
        a: The first sequence.
        b: The second sequence.

    Returns:
        A list containing one longest common subsequence. Empty if ``a`` or
        ``b`` is empty, or if they share no common elements.
    """
    n, m = len(a), len(b)
    table = [[0] * (m + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                table[i][j] = table[i - 1][j - 1] + 1
            else:
                table[i][j] = max(table[i - 1][j], table[i][j - 1])

    subsequence: list[T] = []
    i, j = n, m
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            subsequence.append(a[i - 1])
            i -= 1
            j -= 1
        elif table[i - 1][j] >= table[i][j - 1]:
            i -= 1
        else:
            j -= 1

    subsequence.reverse()
    return subsequence
