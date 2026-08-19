"""Top-down merge sort.

Time complexity: O(n log n) in the best, average, and worst case, since the
list is always split in half regardless of input order, and merging two
halves takes linear time.
Auxiliary space complexity: O(n), for the temporary lists created while
splitting and merging. This implementation always returns a new list; it
never mutates the input.
"""
from typing import Any, List, Sequence


def merge_sort(items: Sequence[Any]) -> List[Any]:
    """Return a new list containing the elements of ``items`` in ascending order.

    Args:
        items: A sequence of mutually comparable elements.

    Returns:
        A new sorted list. The input sequence is not modified.
    """
    if len(items) < 2:
        return list(items)
    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    return _merge(left, right)


def _merge(left: List[Any], right: List[Any]) -> List[Any]:
    """Merge two already-sorted lists into one sorted list."""
    merged: List[Any] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged
