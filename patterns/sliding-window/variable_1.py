def sliding_window_variable(nums, target):
    left = 0
    total = 0
    count = 0

    for right in range(len(nums)):
        # expand
        total += nums[right]

        # shrink
        while total > target:
            total -= nums[left]
            left += 1

        # update
        count += (right + 1 - left)

    return count
