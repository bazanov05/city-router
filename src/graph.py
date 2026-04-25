class Graph:
    def __init__(self):
        self._adjacency = {}

    def add_node(self, node_id: int):
        if node_id not in self._adjacency:
            self._adjacency[node_id] = {}

    def add_edge(self, node1_id: int, node2_id: int, weights: dict):
        self.add_node(node1_id)
        self.add_node(node2_id)

        self._adjacency[node1_id][node2_id] = weights
        self._adjacency[node2_id][node1_id] = weights
