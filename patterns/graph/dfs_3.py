def grid_dfs_flood_fill(grid: list[list[int]], starts: list[tuple[int, int]]) -> set[tuple[int, int]]:
    rows, cols = len(grid), len(grid[0])
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    visited: set[tuple[int, int]] = set()

    def dfs(r: int, c: int) -> None:
        if (r, c) in visited:
            return
        visited.add((r, c))
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited and grid[nr][nc] == 1:
                dfs(nr, nc)

    for r, c in starts:
        dfs(r, c)
    return visited
