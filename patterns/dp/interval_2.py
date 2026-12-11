from functools import lru_cache


def interval_dp(n: int):
    @lru_cache(None)
    def dfs(left: int, right: int):
        if left > right:
            return 0

        res = 0
        for k in range(left, right + 1):
            left_res = dfs(left, k - 1)
            right_res = dfs(k + 1, right)
            res = max(res, left_res + right_res)
        return res

    return dfs(0, n - 1)
