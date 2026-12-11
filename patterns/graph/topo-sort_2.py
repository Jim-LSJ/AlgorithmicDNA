def topo_sort_dfs(n, edges):
    graph = [[] for i in range(n)]
    for u, v in edges:
        graph[u].append(v)

    has_cycle = False
    visited = [0] * n  # 0: not visited, 1: visiting, 2: visited
    results = []

    def dfs(node):
        nonlocal has_cycle
        if visited[node] == 2:
            return
        elif visited[node] == 1:
            has_cycle = True
            return

        visited[node] = 1
        for next_node in graph[node]:
            dfs(next_node)
        visited[node] = 2
        results.append(node)

    for node in range(n):
        dfs(node)

    return results[::-1] if has_cycle == False else []
