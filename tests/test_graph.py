from src.loader import GraphLoader
from src.time_of_day import TimeOfDay


def test_graph_loading():
    filepath = "data/city_small.csv"
    graph = GraphLoader.load_from_csv(filepath)

    assert len(graph) == 50, f"Expected 50 nodes, got {len(graph)}"

    weight_morning = graph.get_weight(0, 9, TimeOfDay.RANO)
    assert weight_morning == 19.0, f"Expected 19.0, got {weight_morning}"

    weight_night = graph.get_weight(0, 9, TimeOfDay.NOC)
    expected_night = 11.0 * 0.75
    assert weight_night == expected_night, f"Expected {expected_night}, got {weight_night}"

    assert graph.get_weight(9, 0, TimeOfDay.RANO) == 19.0
