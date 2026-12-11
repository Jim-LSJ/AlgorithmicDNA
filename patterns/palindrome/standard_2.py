def longest_substring_palindrome_len(s) -> int:
    def expand_from_center(left, right):  # O(N) for one time
        while left >= 0 and right < len(s):
            if s[left] != s[right]:
                break
            left, right = left - 1, right + 1
        return left + 1, right - 1

    max_len = 0
    for i in range(len(s)):
        left_odd, right_odd = expand_from_center(i, i)
        max_len = max(max_len, right_odd - left_odd + 1)
        if i + 1 < len(s):
            left_even, right_even = expand_from_center(i, i + 1)
            max_len = max(max_len, right_even - left_even + 1)

    return max_len
