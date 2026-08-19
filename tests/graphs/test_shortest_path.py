import pytest

from algorithms.graphs.shortest_path import dijkstra, reconstruct_path


WEIGHTED_GRAPH = {
    "A": [("B", 1), ("C", 4)],
    "B": [("C", 2), ("D", 5)],
    "C": [("D", 1)],
    "D": [],
}

GRAPH_WITH_UNREACHABLE_VERTEX = {
    "A": [("B", 1)],
    "B": [],
    "Z": [],
}

NEGATIVE_WEIGHT_GRAPH = {
    "A": [("B", -1)],
    "B": [],
}


def test_dijkstra_computes_shortest_distances():
    distances, _ = dijkstra(WEIGHTED_GRAPH, "A")
    assert distances == {"A": 0, "B": 1, "C": 3, "D": 4}


def test_dijkstra_reconstructs_shortest_path():
    _, predecessors = dijkstra(WEIGHTED_GRAPH, "A")
    assert reconstruct_path(predecessors, "A", "D") == ["A", "B", "C", "D"]


def test_reconstruct_path_to_start_is_single_vertex():
    _, predecessors = dijkstra(WEIGHTED_GRAPH, "A")
    assert reconstruct_path(predecessors, "A", "A") == ["A"]


def test_dijkstra_unreachable_vertex_absent_from_distances():
    distances, _ = dijkstra(GRAPH_WITH_UNREACHABLE_VERTEX, "A")
    assert "Z" not in distances


def test_reconstruct_path_to_unreachable_vertex_raises_value_error():
    _, predecessors = dijkstra(GRAPH_WITH_UNREACHABLE_VERTEX, "A")
    with pytest.raises(ValueError):
        reconstruct_path(predecessors, "A", "Z")


def test_dijkstra_missing_start_vertex_raises_key_error():
    with pytest.raises(KeyError):
        dijkstra(WEIGHTED_GRAPH, "missing")


def test_dijkstra_negative_weight_raises_value_error():
    with pytest.raises(ValueError):
        dijkstra(NEGATIVE_WEIGHT_GRAPH, "A")
