class Solution:

    # Find DFS finishing order.
    def dfs1(self, node: int, graph: list[list[int]], visited: list[bool],
             order: list[int]) -> None:
        visited[node] = True

        for next_node in graph[node]:
            if not visited[next_node]:
                self.dfs1(next_node, graph, visited, order)

        order.append(node)

    # Find SCCs in the transposed graph.
    def dfs2(self, node: int, graphT: list[list[int]], component: list[int],
             component_id: int) -> None:
        component[node] = component_id

        for next_node in graphT[node]:
            if component[next_node] == -1:
                self.dfs2(next_node, graphT, component, component_id)

    def reachableRooms(self, n: int, gates: list[list[int]]) -> int:
        graph = [[] for _ in range(n + 1)]
        graphT = [[] for _ in range(n + 1)]

        # Build graph and its transpose.
        for u, v in gates:
            graph[u].append(v)
            graphT[v].append(u)

        visited = [False] * (n + 1)
        order = []

        # Get finishing order using DFS.
        for i in range(1, n + 1):
            if not visited[i]:
                self.dfs1(i, graph, visited, order)

        component = [-1] * (n + 1)
        component_count = 0

        order.reverse()

        # Extract SCCs using Kosaraju's algorithm.
        for node in order:
            if component[node] == -1:
                self.dfs2(node, graphT, component, component_count)
                component_count += 1

        out_degree = [0] * component_count
        component_size = [0] * component_count

        # Count nodes in each SCC.
        for i in range(1, n + 1):
            component_size[component[i]] += 1

        # Build SCC DAG by counting outgoing edges.
        for u, v in gates:
            if component[u] != component[v]:
                out_degree[component[u]] += 1

        sink = -1

        # A unique sink SCC contains all valid rooms.
        for i in range(component_count):
            if out_degree[i] == 0:
                if sink != -1:
                    return 0
                sink = i

        return component_size[sink]