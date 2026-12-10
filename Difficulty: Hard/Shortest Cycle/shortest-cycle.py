class Solution:

    # BFS function to find shortest cycle starting from node 'src'
    def bfs(self, src: int, adj: list[list[int]]) -> int:
        V = len(adj)
        dist = [int(1e9)] * V
        par = [-1] * V
        q = deque()

        dist[src] = 0
        q.append(src)

        ans = float('inf')

        while q:
            x = q.popleft()

            for child in adj[x]:

                # If not visited yet
                if dist[child] == int(1e9):
                    dist[child] = dist[x] + 1
                    par[child] = x
                    q.append(child)

                # If visited and not parent
                elif par[x] != child and par[child] != x:
                    ans = min(ans, dist[x] + dist[child] + 1)

        return ans

    def shortCycle(self, adj: list[list[int]]) -> int:
        V = len(adj)
        ans = float('inf')

        # Run BFS from every vertex
        for i in range(V):
            ans = min(ans, self.bfs(i, adj))

        # If no cycle exists
        if ans == float('inf'):
            return -1

        return ans