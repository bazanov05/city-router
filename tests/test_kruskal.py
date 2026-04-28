import pytest
from src.loader import GraphLoader
from src.time_of_day import TimeOfDay
from src.algorithm import Kruskal


@pytest.fixture
def kruskal_solver():
    """Fixture to initialize Kruskal solver with city_small.csv."""
    graph = GraphLoader.load_from_csv("data/city_small.csv")
    return Kruskal(graph)


def test_mst_edge_count(kruskal_solver):
    """
    In city_small.csv we have 50 nodes and 4 components:
    - Island 1: {0, 3, 9, 20}
    - Island 2: {16, 41}
    - Island 3: {26, 35}
    - Main component: the rest
    Number of edges in MSF should be N - K = 50 - 4 = 46.
    """
    mst = kruskal_solver.find_mst(TimeOfDay.RANO)
    assert len(mst) == 46


def test_mst_is_cheaper_than_all_edges(kruskal_solver):
    """The total cost of MST should be less than the sum of all available edges."""
    all_edges_cost = 0
    seen_edges = set()

    graph = kruskal_solver._graph
    for u in graph.nodes():
        for v in graph.neighbours(u):
            edge = tuple(sorted((u, v)))
            if edge not in seen_edges:
                all_edges_cost += graph.get_weight(u, v, TimeOfDay.RANO)
                seen_edges.add(edge)

    mst = kruskal_solver.find_mst(TimeOfDay.RANO)
    mst_cost = sum(edge[0] for edge in mst)

    assert mst_cost < all_edges_cost


def test_mst_night_multiplier(kruskal_solver):
    """Check if MST total cost correctly reflects the 0.75x night multiplier."""
    mst_afternoon = kruskal_solver.find_mst(TimeOfDay.POPOLUDNIE)
    mst_night = kruskal_solver.find_mst(TimeOfDay.NOC)

    cost_afternoon = sum(edge[0] for edge in mst_afternoon)
    cost_night = sum(edge[0] for edge in mst_night)

    assert cost_night == pytest.approx(cost_afternoon * 0.75)


def test_specific_island_connection(kruskal_solver):
    """
    On the 'island' (0, 3, 9, 20), the cheapest edges should be selected.
    For RANO: (0,20) cost 11, (9,3) cost 19, (0,9) cost 19, (20,3) cost 25.
    MST should include (0,20), (9,3) and one of the 19-cost edges.
    """
    mst = kruskal_solver.find_mst(TimeOfDay.RANO)
    island_nodes = {0, 3, 9, 20}
    # Filter edges where both nodes are on the island
    island_edges = [e for e in mst if e[1] in island_nodes and e[2] in island_nodes]

    # To connect 4 nodes we need 3 edges
    assert len(island_edges) == 3
    # Smallest edge (0, 20) with cost 11 must be there
    assert any(e[0] == 11.0 for e in island_edges)
