from src.time_of_day import TimeOfDay


class Graph:
    def __init__(self):
        self._adjacency = {}

    def _add_node(self, node_id: int):
        """
        Private helper — ensures a node exists in the adjacency dict
        before an edge is added to it. Called internally by add_edge().
        Creates an empty neighbour dict for the node if not already present.
        """
        if node_id not in self._adjacency:
            self._adjacency[node_id] = {}

    def add_edge(self, node1_id: int, node2_id: int, weights: dict):
        """
        Adds an undirected weighted edge between two nodes.
        Registers both nodes if they don't exist yet, then stores
        the weights dict in both directions.
        """
        self._add_node(node1_id)
        self._add_node(node2_id)

        self._adjacency[node1_id][node2_id] = weights
        self._adjacency[node2_id][node1_id] = weights

    def neighbours(self, node_id: int) -> list:
        """
        Returns the adjacency list for a given node.
        If the given node is not in the dict - returns empty list.
        """
        if node_id not in self._adjacency:
            return []

        return list(self._adjacency[node_id].keys())

    def nodes(self) -> list:
        """
        Returns a list of all node IDs in the graph.
        """
        return list(self._adjacency.keys())

    def __len__(self) -> int:
        """
        Returns the length of the graph,
        will be used in loops in the future.
        """
        return len(self._adjacency)

    def __contains__(self, node_id: int) -> bool:
        """
        Allows using the 'in' operator to check if a node exists in the graph.
        """
        return node_id in self._adjacency

    def get_weight(self, node_u, node_v, time_period: TimeOfDay) -> float:
        """
        Returns the travel time between two connected nodes for a specific time of day.
        Night time is calculated as 75% of the afternoon time.
        Raises KeyError if the edge does not exist.
        """
        if node_v not in self._adjacency or node_u not in self._adjacency[node_v]:
            raise KeyError(f"No edge between nodes {node_u} and {node_v}")

        weights = self._adjacency[node_u][node_v]

        match(time_period):
            case TimeOfDay.RANO:
                return weights["czas_rano"]
            case TimeOfDay.POPOLUDNIE:
                return weights["czas_popoludnie"]
            case TimeOfDay.WIECZOR:
                return weights["czas_wieczor"]
            case TimeOfDay.NOC:
                return weights["czas_popoludnie"] * 0.75
