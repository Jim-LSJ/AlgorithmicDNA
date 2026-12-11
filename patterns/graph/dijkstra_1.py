import heapq
import math


def dijkstra(n, graph, src):
    # Time complexity = O((V+E) log V), Space complexity = O(V+E)
    # Requires non-negative weights
    min_dist = [math.inf] * n
    min_dist[src] = 0
    heap = [(0, src)]

    while heap:
        prev_dist, node = heapq.heappop(heap)
        if min_dist[node] < prev_dist:
            continue
        min_dist[node] = prev_dist
        for next_node, dist in graph[node]:
            if min_dist[next_node] > prev_dist + dist:
                min_dist[next_node] = prev_dist + dist
                heapq.heappush(heap, (prev_dist + dist, next_node))

    return min_dist  # minimum distance from src to node = min_dist[node]
