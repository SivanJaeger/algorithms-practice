import pytest

from algorithms.graphs.traversal import breadth_first_search, depth_first_search


CONNECTED_GRAPH = {
    "A": ["B", "C"],
    "B": ["D"],
    "C": ["D"],
    "D": [],
}

CYCLIC_GRAPH = {
    "A": ["B"],
    "B": ["C"],
    "C": ["A"],
}

DISCONNECTED_GRAPH = {
    "A": ["B"],
    "B": [],
    "C": ["D"],
    "D": [],
}

ISOLATED_VERTEX_GRAPH = {
    "A": ["B"],
    "B": [],
    "Z": [],
}


def test_bfs_connected_graph_visits_all_vertices():
    order = breadth_first_search(CONNECTED_GRAPH, "A")
    assert order[0] == "A"
    assert set(order) == {"A", "B", "C", "D"}


def test_dfs_connected_graph_visits_all_vertices():
    order = depth_first_search(CONNECTED_GRAPH, "A")
    assert order[0] == "A"
    assert set(order) == {"A", "B", "C", "D"}


def test_bfs_cyclic_graph_terminates_and_visits_once():
    order = breadth_first_search(CYCLIC_GRAPH, "A")
    assert order == ["A", "B", "C"]


def test_dfs_cyclic_graph_terminates_and_visits_once():
    order = depth_first_search(CYCLIC_GRAPH, "A")
    assert order == ["A", "B", "C"]


def test_bfs_isolated_vertex_not_reached_from_elsewhere():
    order = breadth_first_search(ISOLATED_VERTEX_GRAPH, "A")
    assert "Z" not in order


def test_dfs_starting_at_isolated_vertex_returns_only_itself():
    order = depth_first_search(ISOLATED_VERTEX_GRAPH, "Z")
    assert order == ["Z"]


def test_bfs_disconnected_graph_only_reaches_its_component():
    order = breadth_first_search(DISCONNECTED_GRAPH, "A")
    assert set(order) == {"A", "B"}


def test_dfs_disconnected_graph_only_reaches_its_component():
    order = depth_first_search(DISCONNECTED_GRAPH, "C")
    assert set(order) == {"C", "D"}


def test_bfs_missing_start_vertex_raises_key_error():
    with pytest.raises(KeyError):
        breadth_first_search(CONNECTED_GRAPH, "missing")


def test_dfs_missing_start_vertex_raises_key_error():
    with pytest.raises(KeyError):
        depth_first_search(CONNECTED_GRAPH, "missing")
