from functools import lru_cache


def digit_dp(n: int) -> int:
    digits = str(n)

    @lru_cache(None)
    def dfs(pos: int, cnt: int, tight: bool) -> int:
        if pos == len(digits):
            return cnt

        limit = int(digits[pos]) if tight else 9
        total = 0
        for d in range(limit + 1):
            total += dfs(
                pos + 1,
                cnt + (1 if d == 1 else 0),
                tight and (d == limit),
            )
        return total

    return dfs(0, 0, True)
