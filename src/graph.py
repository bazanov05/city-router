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

    def neighbours(self, node_id: int) -> dict:
        """
        Returns the adjacency dict for a given node.
        If the given node is not in the dict - returns empty dict.
        """
        if node_id not in self._adjacency:
            return {}

        return self._adjacency[node_id]

    def nodes(self) -> list:
        """
        Returns a list of all node IDs in the graph.
        """
        return list(self._adjacency.keys())

    def __len__(self)  -> int:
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
