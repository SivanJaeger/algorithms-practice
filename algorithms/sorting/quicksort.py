"""Functional (non-in-place) quicksort using list comprehensions.

Time complexity: O(n log n) on average, since the pivot typically splits the
list into two roughly equal halves across O(log n) levels of recursion.
Worst case is O(n^2), which happens when each pivot choice fails to split
the remaining elements evenly (e.g. an already-sorted list combined with a
poor pivot strategy).
Auxiliary space complexity: O(n) per level of recursion for the new lists
built by the comprehensions, plus O(n) for the recursion stack in the worst
case, giving O(n) on average and O(n^2) total allocation in the worst case.
This implementation always returns a new list; it never mutates the input.
"""
from typing import Any, List, Sequence


def quicksort(items: Sequence[Any]) -> List[Any]:
    """Return a new list containing the elements of ``items`` in ascending order.

    Args:
        items: A sequence of mutually comparable elements.

    Returns:
        A new sorted list. The input sequence is not modified.
    """
    if len(items) < 2:
        return list(items)
    pivot = items[len(items) // 2]
    less = [x for x in items if x < pivot]
    equal = [x for x in items if x == pivot]
    greater = [x for x in items if x > pivot]
    return quicksort(less) + equal + quicksort(greater)
