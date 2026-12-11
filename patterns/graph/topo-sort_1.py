from collections import deque


def topo_sort_bfs(n, edges):
    graph = [[] for i in range(n)]
    in_degree = [0 for i in range(n)]  # [0] * n
    for u, v in edges:
        graph[u].append(v)
        in_degree[v] += 1

    order = []
    queue = deque([i for i in range(n) if in_degree[i] == 0])
    while queue:
        curr_node = queue.popleft()
        order.append(curr_node)
        for next_node in graph[curr_node]:
            in_degree[next_node] -= 1
            if in_degree[next_node] == 0:
                queue.append(next_node)

    return order if len(order) == len(graph) else []  # cycle detection
