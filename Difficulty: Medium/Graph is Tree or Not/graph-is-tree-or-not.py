class Solution:

    # Find the representative of a set using path compression.
    def findParent(self, node, parent):
        if parent[node] == node:
            return node

        parent[node] = self.findParent(parent[node], parent)
        return parent[node]

    # Merge two sets using union by rank.
    def unionSets(self, u, v, parent, rank):
        pu = self.findParent(u, parent)
        pv = self.findParent(v, parent)

        # If both nodes have the same parent, adding this edge
        # creates a cycle.
        if pu == pv:
            return False

        # Attach the smaller rank tree under the larger rank
        # tree.
        if rank[pu] < rank[pv]:
            parent[pu] = pv
        elif rank[pu] > rank[pv]:
            parent[pv] = pu
        else:
            parent[pv] = pu
            rank[pu] += 1

        return True

    def isTree(self, V: int, edges: list[list[int]]) -> bool:

        # A tree with V nodes must have exactly V - 1 edges.
        if len(edges) != V - 1:
            return False

        # Initially, every node belongs to its own set.
        parent = list(range(V))
        rank = [0] * V

        # Process every edge.
        for edge in edges:
            u = edge[0]
            v = edge[1]

            # If both nodes are already in the same set,
            # this edge creates a cycle.
            if not self.unionSets(u, v, parent, rank):
                return False

        # With V - 1 edges and no cycle, the graph is a tree.
        return True