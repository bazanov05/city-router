from src.loader import GraphLoader
from src.time_of_day import TimeOfDay
import pytest


def test_graph_loading():
    filepath = "data/city_small.csv"

    graph = GraphLoader.load_from_csv(filepath)
    assert len(graph) == 50

    weight_morning = graph.get_weight(0, 9, TimeOfDay.RANO)
    assert weight_morning == 19.0

    weight_night = graph.get_weight(0, 9, TimeOfDay.NOC)
    expected_night = 11.0 * 0.75

    assert weight_night == expected_night
    assert graph.get_weight(9, 0, TimeOfDay.RANO) == 19.0


def test_graph_structure_and_errors():
    graph = GraphLoader.load_from_csv("data/city_small.csv")
    assert 0 in graph
    assert 999 not in graph
    adj_0 = graph.neighbours(0)
    assert 9 in adj_0
    assert 20 in adj_0
    assert len(adj_0) == 2

    with pytest.raises(KeyError):
        graph.get_weight(0, 1, TimeOfDay.RANO)

    with pytest.raises(KeyError):
        graph.get_weight(0, 999, TimeOfDay.RANO)
