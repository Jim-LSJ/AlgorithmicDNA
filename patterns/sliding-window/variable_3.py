def sliding_window_min_len(nums, target):
    left = 0
    total = 0
    min_len = float("inf")

    for right in range(len(nums)):
        # expand
        total += nums[right]

        # shrink while valid & update
        while total >= target:
            min_len = min(min_len, right + 1 - left)
            total -= nums[left]
            left += 1

    return 0 if min_len == float("inf") else min_len
