from collections import defaultdict


def hierholzer(edges):
    # Time complexity = O(V + E), Space complexity = O(V + E)
    graph = defaultdict(list)
    in_degree = defaultdict(int)
    out_degree = defaultdict(int)

    for u, v in edges:
        graph[u].append(v)
        in_degree[v] += 1
        out_degree[u] += 1

    # find initial point
    start_node = edges[0][0]
    for node in in_degree:
        if out_degree[node] - in_degree[node] == 1:
            start_node = node
            break

    reverse_order = []
    stack = [start_node]
    while stack:
        node = stack[-1]
        if graph[node]:
            next_node = graph[node].pop()  # pop the path
            stack.append(next_node)
        else:  # reached the end for the current path
            reverse_order.append(stack.pop())

    order = reverse_order[::-1]
    return order
