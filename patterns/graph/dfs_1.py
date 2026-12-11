def graph_dfs(n: int, graph: list[list[int]], src: int) -> list[int]:
    visited = [False] * n
    order = []

    def dfs(node: int) -> None:
        visited[node] = True
        order.append(node)
        for neighbor in graph[node]:
            if not visited[neighbor]:
                dfs(neighbor)

    dfs(src)
    return order
