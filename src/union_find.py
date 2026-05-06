class UnionFind:
    """
    Data structure dedicated to union sets of elements
    and find elements in those sets. Each set has its own
    representative, which is returned by the find() method.
    """
    def __init__(self, nodes: list):
        # using dict prevents IndexError

        # at the begining each node is it's own root/boss
        self._parents = {node: node for node in nodes}
        # at the beginign each tree has 0 height
        self._ranks = {node: 0 for node in nodes}

    def _find(self, node: int) -> int:
        """
        Recursively finds the representative of a group
        using Path Compression - root becomes the direct parent of the node.
        This makes future finds nearly instantaneous.
        """
        # if the node is not it's own root - look further
        if self._parents[node] != node:
            self._parents[node] = self._find(self._parents[node])
        return self._parents[node]

    def union(self, node1: int, node2: int) -> bool:
        """
        Unions two groups based on their rank (height).
        Returns True if groups were joined.
        Returns False if they were already in the same group (cycle detected).
        """
        node1_root = self._find(node1)
        node2_root = self._find(node2)

        # if nodes are in the same group - there is a path between them
        # so making a direct route between them would make a cycle
        if node1_root == node2_root:
            return False

        # the logic of joining the shorter tree to a taller one
        if self._ranks[node1_root] > self._ranks[node2_root]:
            self._parents[node2_root] = node1_root
        elif self._ranks[node1_root] < self._ranks[node2_root]:
            self._parents[node1_root] = node2_root
        # if two trees have the same hieght - join right one to left one
        # and increase the ranking of the left tree
        else:
            self._parents[node2_root] = node1_root
            self._ranks[node1_root] += 1

        return True
