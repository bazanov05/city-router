import pytest
from src.loader import GraphLoader
from src.union_find import UnionFind


@pytest.fixture
def union_find_solver():
    graph = GraphLoader.load_from_csv("data/city_small.csv")
    nodes = graph.nodes()
    return UnionFind(nodes)


def test_initial_state(union_find_solver):
    """
    Test if each node is its own representative at initialization.
    """
    assert union_find_solver._find(0) == 0
    assert union_find_solver._find(9) == 9


def test_union_success(union_find_solver):
    """
    Test if union correctly joins two separate sets and returns True.
    """
    assert union_find_solver.union(0, 9) is True
    assert union_find_solver._find(0) == union_find_solver._find(9)


def test_union_cycle_detection(union_find_solver):
    """
    Test if union returns False when trying to connect nodes
    that are already in the same set (prevents cycles).
    """
    union_find_solver.union(0, 9)
    union_find_solver.union(9, 20)

    # 0 and 20 are connected via 9. Direct connection is a cycle.
    assert union_find_solver.union(0, 20) is False


def test_path_compression(union_find_solver):
    """
    Test if path compression flattens the tree structure,
    making all nodes point directly to the main root.
    """
    union_find_solver.union(0, 1)
    union_find_solver.union(1, 2)
    union_find_solver.union(2, 3)

    # Trigger path compression
    root = union_find_solver._find(0)

    # All nodes in the path should now point directly to the root
    assert union_find_solver._parents[0] == root
    assert union_find_solver._parents[1] == root
    assert union_find_solver._parents[2] == root


def test_independent_sets(union_find_solver):
    """
    Test if two separate unions remain completely independent.
    """
    union_find_solver.union(0, 1)
    union_find_solver.union(2, 3)

    assert union_find_solver._find(0) == union_find_solver._find(1)
    assert union_find_solver._find(2) == union_find_solver._find(3)
    assert union_find_solver._find(0) != union_find_solver._find(2)


def test_rank_logic(union_find_solver):
    """
    Test if a shorter tree is properly attached to the root of a taller tree.
    """
    union_find_solver.union(0, 1)  # rank of 0 becomes 1
    union_find_solver.union(2, 3)  # rank of 2 becomes 1
    union_find_solver.union(4, 5)  # rank of 4 becomes 1
    union_find_solver.union(2, 4)  # rank of 2 becomes 2

    union_find_solver.union(0, 2)
    root = union_find_solver._find(0)

    # Root must be 2, because it had a higher rank (2 vs 1)
    assert root == union_find_solver._find(2)
    assert union_find_solver._ranks[root] == 2


def test_self_union(union_find_solver):
    """
    Test if union on the exact same node returns False.
    """
    assert union_find_solver.union(0, 0) is False


def test_missing_node(union_find_solver):
    """
    Test if querying a non-existent node raises a KeyError.
    """
    with pytest.raises(KeyError):
        union_find_solver._find(999)
