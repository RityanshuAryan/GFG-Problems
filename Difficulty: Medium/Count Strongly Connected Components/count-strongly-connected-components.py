class Solution:

    # Store vertices according to their DFS finishing time
    def fillOrder(self, u, adj, visited, st):
        visited[u] = True

        for v in adj[u]:
            if not visited[v]:
                self.fillOrder(v, adj, visited, st)

        # Push after visiting all adjacent vertices
        st.append(u)

    # DFS on the transpose graph to find one SCC
    def dfsTranspose(self, u, transpose, visited):
        visited[u] = True

        for v in transpose[u]:
            if not visited[v]:
                self.dfsTranspose(v, transpose, visited)

    def countSCC(self, adj):
        V = len(adj)
        transpose = [[] for _ in range(V)]

        # Build the transpose graph
        for u in range(V):
            for v in adj[u]:
                transpose[v].append(u)

        st = []
        visited = [False] * V

        # First DFS: store vertices by finishing time
        for i in range(V):
            if not visited[i]:
                self.fillOrder(i, adj, visited, st)

        # Reset visited for the second DFS
        visited = [False] * V

        sccCount = 0

        # Process vertices in decreasing finishing order
        while st:
            u = st.pop()

            if not visited[u]:
                # Each DFS gives one strongly connected component
                self.dfsTranspose(u, transpose, visited)
                sccCount += 1

        return sccCount