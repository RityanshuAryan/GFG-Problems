class Solution:

    # DFS function to explore all reachable nodes from 'u'
    def dfs(self, u: int, adj: list[list[int]], vis: list[bool]) -> None:

        # mark current node as visited
        vis[u] = True

        for v in adj[u]:
            if not vis[v]:

                # visit all neighbors
                self.dfs(v, adj, vis)

    def findAncestors(self, adj: list[list[int]]) -> list[list[int]]:

        V = len(adj)

        # Create reversed adjacency list
        adjRev = [[] for _ in range(V)]

        for u in range(V):
            for v in adj[u]:

                # reverse the edge: v -> u
                adjRev[v].append(u)

        # store ancestors of each node
        res = []

        for i in range(V):

            # visited array for DFS
            vis = [False] * V

            # DFS from node i in reversed graph
            self.dfs(i, adjRev, vis)

            # Collect all visited nodes except the node itself as ancestors
            ancestors = []

            for j in range(V):
                if vis[j] and i != j:
                    ancestors.append(j)

            res.append(ancestors)

        return res