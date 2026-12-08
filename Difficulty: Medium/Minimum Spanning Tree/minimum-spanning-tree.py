class Solution:

    def primMST(self, adj: list[list[list[int]]]) -> int:
        V = len(adj)

        # Min-heap storing {weight, vertex}
        pq = []

        # Marks vertices already taken in MST
        visited = [False] * V

        res = 0

        # Start from node 0
        heapq.heappush(pq, (0, 0))

        while pq:
            p = heapq.heappop(pq)

            wt = p[0]
            u = p[1]

            if visited[u]:
                continue

            res += wt
            visited[u] = True

            # Push adjacent edges
            for v in adj[u]:
                if not visited[v[0]]:
                    heapq.heappush(pq, (v[1], v[0]))

        return res