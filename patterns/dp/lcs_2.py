def lcs_1d(s1, s2):
    if len(s1) < len(s2):
        s1, s2 = s2, s1

    dp = [0 for j in range(len(s2) + 1)]
    for i in range(1, len(s1) + 1):
        pre_dp = dp[:]
        for j in range(1, len(s2) + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[j] = pre_dp[j - 1] + 1
            else:
                dp[j] = max(pre_dp[j], dp[j - 1])

    return dp[len(s2)]
