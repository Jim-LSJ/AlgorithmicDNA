def combine_reuse(nums, k):
    results = []
    nums.sort()

    def backtrack(start, prefix):
        if len(prefix) == k:
            results.append(prefix[:])
            return
        for i in range(start, len(nums)):
            prefix.append(nums[i])
            backtrack(i, prefix)
            prefix.pop()

    backtrack(0, [])
    return results
