def grid_dfs_backtrack(grid: list[list[str]], target: str) -> bool:
    rows, cols = len(grid), len(grid[0])
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    def dfs(r: int, c: int, idx: int) -> bool:
        if idx == len(target):
            return True
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != target[idx]:
            return False

        saved = grid[r][c]
        grid[r][c] = "#"
        for dr, dc in directions:
            if dfs(r + dr, c + dc, idx + 1):
                grid[r][c] = saved
                return True
        grid[r][c] = saved
        return False

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == target[0] and dfs(r, c, 0):
                return True
    return False
