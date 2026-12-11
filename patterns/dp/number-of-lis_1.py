def number_of_lis_dp(nums):
    n = len(nums)
    dp = [1 for i in range(n)]  # dp[i] = longest length ending at nums[i]
    count = [1 for i in range(n)]

    for i in range(n):
        for j in range(i):
            if nums[j] < nums[i]:
                if dp[i] < dp[j] + 1:
                    dp[i] = dp[j] + 1
                    count[i] = count[j]
                elif dp[i] == dp[j] + 1:
                    count[i] += count[j]

    max_length = max(dp)
    total_count = sum(count[i] for i in range(len(count)) if dp[i] == max_length)
    return total_count
