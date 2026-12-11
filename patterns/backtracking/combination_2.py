def combine_no_dup(nums, k):
    results = []
    nums.sort()

    def backtrack(start, prefix):
        if len(prefix) == k:
            results.append(prefix[:])
            return
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue
            prefix.append(nums[i])
            backtrack(i + 1, prefix)
            prefix.pop()

    backtrack(0, [])
    return results
