class Solution:

    def dfs(self, node, adj, visited, dist):
        visited[node] = True
        tempAns = -1

        # Continue DFS for all neighbors
        for nbr in adj[node]:

            # If not visited, assign distance and continue DFS
            if not visited[nbr]:
                dist[nbr] = dist[node] + 1
                tempAns = max(tempAns, self.dfs(nbr, adj, visited, dist))

            # If already in the current recursion path, cycle found
            elif dist[nbr] != -1:
                tempAns = max(tempAns, dist[node] - dist[nbr] + 1)

        # Remove from recursion stack
        dist[node] = -1
        return tempAns

    def longestCycle(self, adj: list[list[int]]) -> int:
        V = len(adj)

        visited = [False] * V
        dist = [-1] * V
        ans = -1

        for i in range(V):
            if not visited[i]:
                dist[i] = 0
                ans = max(ans, self.dfs(i, adj, visited, dist))

        return ans