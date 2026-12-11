import math


def bellman_ford(n, edges, src):
    # Time complexity = O(V * E), Space complexity = O(V)
    dist = [math.inf] * n
    dist[src] = 0

    for i in range(n - 1):
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w

    for u, v, w in edges:
        if dist[u] + w < dist[v]:
            return -1  # negative cycle happens

    return dist
