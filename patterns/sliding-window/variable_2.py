from collections import defaultdict


def sliding_window_max_len(s: str) -> int:
    left = 0
    window_count = defaultdict(int)
    max_len = 0

    for right in range(len(s)):
        # expand
        window_count[s[right]] += 1

        # shrink while invalid
        while window_count[s[right]] > 1:
            window_count[s[left]] -= 1
            left += 1

        # update
        max_len = max(max_len, right + 1 - left)

    return max_len
