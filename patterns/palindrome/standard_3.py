def longest_subsequence_palindrome_len(s) -> int:
    # LCS with O(N^2) Time and O(N) Space
    dp = [0 for i in range(len(s) + 1)]
    reversed_s = s[::-1]
    for i in range(1, len(s) + 1):
        pre_dp = dp[:]
        for j in range(1, len(s) + 1):
            if s[i - 1] == reversed_s[j - 1]:
                dp[j] = pre_dp[j - 1] + 1
            else:
                dp[j] = max(dp[j - 1], pre_dp[j])

    return dp[len(s)]
