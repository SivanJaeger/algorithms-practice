"""Breadth-first and depth-first traversal over an adjacency-list graph.

A graph is represented as a dict mapping each vertex to a list of its
neighboring vertices, e.g. ``{"A": ["B", "C"], "B": [], "C": []}``. Vertices
with no outgoing edges must still appear as keys with an empty list, so
isolated vertices are handled the same way as connected ones.

Time complexity: O(V + E) for both traversals, since every vertex is
visited once and every edge is examined once.
Auxiliary space complexity: O(V), for the visited set and the queue/stack
used to drive the traversal.
"""
from collections import deque
from typing import Deque, Dict, List


Graph = Dict[str, List[str]]


def breadth_first_search(graph: Graph, start: str) -> List[str]:
    """Return the vertices of ``graph`` in breadth-first order from ``start``.

    Args:
        graph: An adjacency-list graph. May be cyclic or disconnected.
        start: The vertex to begin the traversal from.

    Returns:
        A list of vertices in the order they were first visited. Vertices
        unreachable from ``start`` are omitted.

    Raises:
        KeyError: If ``start`` is not a vertex in ``graph``.
    """
    if start not in graph:
        raise KeyError(f"start vertex {start!r} is not in the graph")

    visited = {start}
    order = [start]
    queue: Deque[str] = deque([start])
    while queue:
        vertex = queue.popleft()
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                order.append(neighbor)
                queue.append(neighbor)
    return order


def depth_first_search(graph: Graph, start: str) -> List[str]:
    """Return the vertices of ``graph`` in depth-first order from ``start``.

    Args:
        graph: An adjacency-list graph. May be cyclic or disconnected.
        start: The vertex to begin the traversal from.

    Returns:
        A list of vertices in the order they were first visited. Vertices
        unreachable from ``start`` are omitted.

    Raises:
        KeyError: If ``start`` is not a vertex in ``graph``.
    """
    if start not in graph:
        raise KeyError(f"start vertex {start!r} is not in the graph")

    visited = set()
    order: List[str] = []

    def visit(vertex: str) -> None:
        visited.add(vertex)
        order.append(vertex)
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visit(neighbor)

    visit(start)
    return order
