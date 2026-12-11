def bfs_level(n, graph, src):
    visited = [False] * n
    visited[src] = True
    level = [src]

    while level:
        next_level = []
        for node in level:
            for neighbor in graph[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    next_level.append(neighbor)
        level = next_level
