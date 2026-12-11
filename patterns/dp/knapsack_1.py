def complete_knapsack_min(items: list[int], target: int) -> int:
    dp = [float("inf")] * (target + 1)
    dp[0] = 0

    for item in items:
        for x in range(item, target + 1):
            dp[x] = min(dp[x], dp[x - item] + 1)

    return dp[target] if dp[target] != float("inf") else -1
