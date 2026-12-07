class Solution:

    def findCheapestCost(self, V: int, edges: list[list[int]], src: int,
                         dst: int, k: int) -> int:

        maxCost = 1000000

        # List for storing minimum cost
        cost = [maxCost] * V

        cost[src] = 0

        # Relax all edges at most k + 1 times
        for i in range(k + 1):

            curr = cost[:]

            for edge in edges:

                u = edge[0]
                v = edge[1]
                wt = edge[2]

                # If source node is reachable
                if cost[u] != maxCost:

                    # Relax the edge
                    curr[v] = min(curr[v], cost[u] + wt)

            cost = curr

        # If destination is unreachable
        if cost[dst] == maxCost:
            return -1

        return cost[dst]