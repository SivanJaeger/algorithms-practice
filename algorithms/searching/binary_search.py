"""Iterative binary search over a sorted sequence.

Time complexity: O(1) best case, when the target is found on the first
comparison; O(log n) average and worst case, since each subsequent
comparison halves the remaining search space.
Auxiliary space complexity: O(1), since the search uses a fixed number of
index variables regardless of input size.
"""
from typing import Any, Sequence


def binary_search(arr: Sequence[Any], target: Any) -> int:
    """Find the index of ``target`` in a sorted sequence.

    The input sequence must already be sorted in ascending order; behavior
    is undefined (results are not meaningful) if it is not.

    Args:
        arr: A sequence sorted in ascending order.
        target: The value to search for.

    Returns:
        The index of ``target`` in ``arr`` if present, otherwise -1.
    """
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
