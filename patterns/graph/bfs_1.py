from collections import deque


def bfs_queue(n, graph, src):
    visited = [False] * n
    visited[src] = True
    queue = deque([src])  # double-ended queue

    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if not visited[neighbor]:
                visited[neighbor] = True
                queue.append(neighbor)
