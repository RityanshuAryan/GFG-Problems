class Solution:

    def isCyclic(self, adj: list[list[int]]) -> bool:
        V = len(adj)

        # Store indegree of each vertex
        inDegree = [0] * V

        # Queue to process vertices with indegree 0
        q = deque()

        # Count of processed vertices
        visited = 0

        # Compute indegree of every vertex
        for u in range(V):
            for v in adj[u]:
                inDegree[v] += 1

        # Push all vertices having indegree 0 into the queue
        for u in range(V):
            if inDegree[u] == 0:
                q.append(u)

        # Perform Kahn's Algorithm (BFS)
        while q:
            u = q.popleft()
            visited += 1

            # Reduce indegree of adjacent vertices
            for v in adj[u]:
                inDegree[v] -= 1

                # If indegree becomes 0, add it to the queue
                if inDegree[v] == 0:
                    q.append(v)

        # If all vertices are processed, a cycle exists
        return visited != V