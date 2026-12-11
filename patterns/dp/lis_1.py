def lis_dp(nums):
    n = len(nums)
    dp = [1 for i in range(n)]

    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)

    return max(dp)
