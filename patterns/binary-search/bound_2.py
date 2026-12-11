def upper_bound(nums, target):
    left, right = 0, len(nums)   # ! boundary is different from regular BS
    while left < right:          # ! using '<', not '<='
        mid = left + (right - left) // 2
        if nums[mid] <= target:  # finally nums[left] > target
            left = mid + 1
        else:
            right = mid

    return left
