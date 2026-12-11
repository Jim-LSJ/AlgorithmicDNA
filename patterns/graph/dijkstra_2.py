import heapq


def dijkstra_k_steps(graph, src, max_step):
    # Time complexity = O(k V log V + E), Space complexity = O(V+E)
    min_dist = dict()  # {(node, step): dist}
    heap = [(0, src, 0)]

    while heap:
        prev_dist, node, step = heapq.heappop(heap)
        if (node, step) in min_dist and min_dist[(node, step)] < prev_dist:
            continue

        min_dist[(node, step)] = prev_dist

        if step >= max_step:
            continue

        for next_node, dist in graph[node]:
            if (next_node, step + 1) not in min_dist or min_dist[(next_node, step + 1)] > prev_dist + dist:
                min_dist[(next_node, step + 1)] = prev_dist + dist
                heapq.heappush(heap, (prev_dist + dist, next_node, step + 1))

    return min_dist
