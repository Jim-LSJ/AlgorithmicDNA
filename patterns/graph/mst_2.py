import heapq


def mst_prim(n, graph):
    # Time complexity = O(E log V), Space complexity = O(V + E)
    heap = [(0, 0)]  # (cost, node)
    min_cost = 0
    visited = [False] * n

    while heap:
        cost, node = heapq.heappop(heap)
        if visited[node]:
            continue

        visited[node] = True
        min_cost += cost

        for next_node, next_cost in graph[node]:
            if not visited[next_node]:
                heapq.heappush(heap, (next_cost, next_node))

    return min_cost if all(visited) else -1
