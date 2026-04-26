import pytest
from src.loader import GraphLoader
from src.time_of_day import TimeOfDay
from src.algorithm import Dijkstra


@pytest.fixture
def dijkstra_solver():
    """Fixture to initialize the graph and Dijkstra solver for testing."""
    graph = GraphLoader.load_from_csv("data/city_small.csv")
    return Dijkstra(graph)


def test_direct_connection(dijkstra_solver):
    """Test the shortest path for a direct connection between two nodes."""
    cost, path = dijkstra_solver.find_shortest_path(0, 9, TimeOfDay.RANO)
    assert cost == 19.0
    assert path == [0, 9]


def test_start_equals_end(dijkstra_solver):
    """Test behavior when start and end nodes are the same."""
    cost, path = dijkstra_solver.find_shortest_path(0, 0, TimeOfDay.RANO)
    assert cost == 0.0
    assert path == [0]


def test_unreachable_target(dijkstra_solver):
    """Test behavior when the target node is not reachable from the start."""
    cost, path = dijkstra_solver.find_shortest_path(0, 42, TimeOfDay.RANO)
    assert cost == float('inf')
    assert path == []


def test_night_time_logic_in_dijkstra(dijkstra_solver):
    """Verify that night time multiplier (0.75) is correctly applied during pathfinding."""
    # 0 -> 9 afternoon is 11.0. Night = 11.0 * 0.75 = 8.25
    cost, path = dijkstra_solver.find_shortest_path(0, 9, TimeOfDay.NOC)
    assert cost == 8.25
    assert path == [0, 9]


def test_shortest_path_selection(dijkstra_solver):
    """Ensure Dijkstra selects the path with the minimum total cost among multiple options."""
    # Route 0 -> 3:
    # Option A: 0-9-3 (19 + 19 = 38)
    # Option B: 0-20-3 (11 + 25 = 36)
    cost, path = dijkstra_solver.find_shortest_path(0, 3, TimeOfDay.RANO)
    assert cost == 36.0
    assert path == [0, 20, 3]


def test_cost_difference_by_time(dijkstra_solver):
    """Verify that the same path has different costs depending on the time of day."""
    # 1 -> 39 morning: 5.0, afternoon: 2.0, night: 1.5
    cost_morning, _ = dijkstra_solver.find_shortest_path(1, 39, TimeOfDay.RANO)
    cost_afternoon, _ = dijkstra_solver.find_shortest_path(1, 39, TimeOfDay.POPOLUDNIE)
    cost_night, _ = dijkstra_solver.find_shortest_path(1, 39, TimeOfDay.NOC)

    assert cost_morning == 5.0
    assert cost_afternoon == 2.0
    assert cost_night == 1.5


def test_path_continuity(dijkstra_solver):
    """Verify that the sum of individual edge weights matches the total returned cost."""
    start, end = 1, 42
    time = TimeOfDay.POPOLUDNIE
    cost, path = dijkstra_solver.find_shortest_path(start, end, time)

    total_weight = 0
    for i in range(len(path) - 1):
        total_weight += dijkstra_solver._graph.get_weight(path[i], path[i+1], time)

    assert cost == total_weight
