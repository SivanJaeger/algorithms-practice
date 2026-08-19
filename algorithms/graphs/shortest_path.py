"""Dijkstra's shortest-path algorithm using a binary heap.

A weighted graph is represented as a dict mapping each vertex to a list of
``(neighbor, weight)`` tuples, e.g. ``{"A": [("B", 2)], "B": []}``. Every
vertex, including ones with no outgoing edges, must appear as a key.

This implementation only supports non-negative edge weights: Dijkstra's
algorithm relies on the invariant that once a vertex is popped from the
priority queue, its shortest distance is final, which does not hold if
edges can have negative weight.

Time complexity: O((V + E) log V), since each vertex is popped from the
heap once and each edge may push one entry onto the heap, each heap
operation costing O(log V).
Auxiliary space complexity: O(V + E), for the distance and predecessor
maps plus the heap, which can hold up to one entry per edge.
"""
from heapq import heappop, heappush
from typing import Dict, List, Optional, Tuple


WeightedGraph = Dict[str, List[Tuple[str, float]]]


def dijkstra(graph: WeightedGraph, start: str) -> Tuple[Dict[str, float], Dict[str, Optional[str]]]:
    """Compute shortest distances and predecessors from ``start``.

    Args:
        graph: A weighted adjacency-list graph with non-negative edge weights.
        start: The vertex to compute shortest paths from.

    Returns:
        A tuple ``(distances, predecessors)``. ``distances`` maps each
        reachable vertex to its shortest distance from ``start``
        (``start`` itself maps to 0). ``predecessors`` maps each reachable
        vertex (other than ``start``) to the vertex that precedes it on a
        shortest path, for use with :func:`reconstruct_path`. Vertices
        unreachable from ``start`` are absent from both dicts.

    Raises:
        KeyError: If ``start`` is not a vertex in ``graph``.
        ValueError: If any edge in ``graph`` has a negative weight.
    """
    if start not in graph:
        raise KeyError(f"start vertex {start!r} is not in the graph")
    for vertex, edges in graph.items():
        for neighbor, weight in edges:
            if weight < 0:
                raise ValueError(
                    f"edge {vertex!r} -> {neighbor!r} has negative weight {weight!r}; "
                    "Dijkstra's algorithm requires non-negative weights"
                )

    distances: Dict[str, float] = {start: 0}
    predecessors: Dict[str, Optional[str]] = {}
    visited = set()
    heap: List[Tuple[float, str]] = [(0, start)]

    while heap:
        dist, vertex = heappop(heap)
        if vertex in visited:
            continue
        visited.add(vertex)

        for neighbor, weight in graph[vertex]:
            new_dist = dist + weight
            if neighbor not in distances or new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                predecessors[neighbor] = vertex
                heappush(heap, (new_dist, neighbor))

    return distances, predecessors


def reconstruct_path(predecessors: Dict[str, Optional[str]], start: str, target: str) -> List[str]:
    """Rebuild the shortest path from ``start`` to ``target``.

    Args:
        predecessors: The predecessor map returned by :func:`dijkstra`.
        start: The start vertex used when computing ``predecessors``.
        target: The vertex to reconstruct the path to.

    Returns:
        The list of vertices from ``start`` to ``target``, inclusive.
        ``[start]`` if ``target == start``.

    Raises:
        ValueError: If ``target`` is unreachable from ``start`` (i.e. not
            ``start`` itself and absent from ``predecessors``).
    """
    if target == start:
        return [start]
    if target not in predecessors:
        raise ValueError(f"{target!r} is unreachable from {start!r}")

    path = [target]
    current = target
    while current != start:
        current = predecessors[current]
        path.append(current)
    path.reverse()
    return path
