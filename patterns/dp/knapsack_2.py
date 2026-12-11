def zero_one_knapsack_subset_sum(items: list[int], target: int) -> bool:
    dp = [False] * (target + 1)
    dp[0] = True

    for item in items:
        for x in range(target, item - 1, -1):
            dp[x] = dp[x] or dp[x - item]

    return dp[target]
