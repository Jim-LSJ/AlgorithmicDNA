def complete_knapsack_count(items: list[int], target: int) -> int:
    dp = [0] * (target + 1)
    dp[0] = 1

    for item in items:
        for x in range(item, target + 1):
            dp[x] += dp[x - item]

    return dp[target]
