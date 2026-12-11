class Solution:

    def farthestNode(self, curr, adj, currentDist, dist, visited):
        if visited[curr]:
            return

        if dist[0] < currentDist:
            # contains an array with index 0
            # having max dist and index 1 having
            # node at that distance from src
            dist[0] = currentDist
            dist[1] = curr

        visited[curr] = True

        for next in adj[curr]:
            if not visited[next]:
                self.farthestNode(next, adj, currentDist + 1, dist, visited)

    def diameter(self, adj: list) -> int:
        V = len(adj)
        dist = [0, 0]
        visited = [False] * V

        # finding node at max distance from 0th node
        self.farthestNode(0, adj, 0, dist, visited)
        end1 = dist[1]

        dist = [0, 0]

        # finding node at max distance
        # from end1 of diameter
        visited2 = [False] * V
        self.farthestNode(end1, adj, 0, dist, visited2)

        return dist[0]