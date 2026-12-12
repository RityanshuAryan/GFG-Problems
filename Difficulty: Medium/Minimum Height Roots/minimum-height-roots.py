class Solution:

    def minHeightRoot(self, adj: list[list[int]]) -> list[int]:
        V = len(adj)

        # Handle the single vertex case.
        if V == 1:
            return [0]

        degree = [0] * V

        # Calculate the degree of each vertex.
        for i in range(V):
            degree[i] = len(adj[i])

        q = deque()

        # Add all leaf vertices (degree 1) to the queue.
        for i in range(V):
            if degree[i] == 1:
                q.append(i)

        nodes = V

        # Remove leaf vertices level by level until at most
        # two vertices remain.
        while nodes > 2:
            leafCount = len(q)
            nodes -= leafCount

            for i in range(leafCount):
                leaf = q.popleft()

                # Remove the current leaf from its neighbors.
                for neighbor in adj[leaf]:
                    degree[neighbor] -= 1

                    # Add a neighbor if it becomes a leaf.
                    if degree[neighbor] == 1:
                        q.append(neighbor)

        # The remaining vertices are the minimum height roots.
        res = []

        while q:
            res.append(q.popleft())

        return res