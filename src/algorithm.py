from src.graph import Graph
from src.time_of_day import TimeOfDay
from heapq import heappop, heappush
from src.union_find import UnionFind


class Dijkstra:
    def __init__(self, graph: Graph):
        self._graph = graph

    def find_shortest_path(self, start: int, end: int, time_period: TimeOfDay):
        """
        Finds the shortest path between two nodes using Dijkstra's algorithm.
        Returns a tuple of (cost, path) where cost is the total travel time
        and path is the list of node IDs from start to end.
        Returns (inf, []) if no path exists between the nodes.
        """
        visited = set()
        predecessors = dict()
        distances = dict()

        distances[start] = 0
        heap = [(0, start)]

        while heap:
            minimal_distance, minimal_node = heappop(heap)

            # skip if we already found a better path to this node
            if minimal_node in visited:
                continue

            if minimal_node == end:
                break

            visited.add(minimal_node)

            neighbours = self._graph.neighbours(minimal_node)
            for neighbour in neighbours:
                if neighbour in visited:
                    continue

                previous_distance_to_neighbour = distances.get(neighbour, float('inf'))
                current_distance_to_neighbour = self._graph.get_weight(minimal_node, neighbour, time_period)

                # only update if we found a shorter path to this neighbour
                if previous_distance_to_neighbour > current_distance_to_neighbour + minimal_distance:
                    distances[neighbour] = current_distance_to_neighbour + minimal_distance
                    heappush(heap, (distances[neighbour], neighbour))
                    predecessors[neighbour] = minimal_node

        path = self._reconstruct_the_path(start, end, predecessors)

        # if the distance was not found - return infinity and empty path list
        return (distances.get(end, float('inf')), path)

    def _reconstruct_the_path(self, start: int, end: int, predecessors: dict) -> list:
        """
        Private helper — reconstructs the path from start to end
        by backtracking through the predecessors dict.
        Called by find_shortest_path after the main loop completes.
        Returns empty list if end was never reached (no path exists).
        """
        if start == end:
            return [start]

        if end not in predecessors:
            return []

        prev = predecessors[end]
        path = []
        path.append(end)

        # go backwards from end to start using predecessors
        while prev != start:
            path.append(prev)
            prev = predecessors[prev]

        path.append(start)
        path.reverse()
        return path


class Kruskal:
    """
    Implements Kruskal's algorithm to find the Minimum Spanning Tree (MST)
    or Minimum Spanning Forest of a weighted undirected graph.
    """
    def __init__(self, graph: Graph):
        """
        Initializes the Kruskal solver with a specific graph instance.
        """
        self._graph = graph

    def find_mst(self, time_of_day: TimeOfDay) -> list:
        """
        Finds the Minimum Spanning Tree (or Forest) using Kruskal's algorithm.
        Returns a list of tuples: (distance, node1, node2).
        """
        all_edges = set()
        minimal_set_of_edges = []
        union_find = UnionFind(nodes=self._graph.nodes())

        # collect unique edges
        for node in self._graph.nodes():
            for neigbour in self._graph.neighbours(node_id=node):
                distance = self._graph.get_weight(node_u=node, node_v=neigbour, time_period=time_of_day)

                # normalise edge to aviod duplicates in set
                u, v = min(node, neigbour), max(node, neigbour)
                if (distance, u, v) not in all_edges:
                    all_edges.add((distance, u, v))

        sorted_edges = sorted(all_edges)

        for edge in sorted_edges:
            distance, node1, node2 = edge
            if union_find.union(node1, node2):
                # if union() returns true, it means that this route will not create a cycle
                minimal_set_of_edges.append(edge)

        return minimal_set_of_edges
