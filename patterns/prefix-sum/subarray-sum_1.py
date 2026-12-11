from collections import defaultdict


def subarray_sum(nums, target):
    count = 0
    curr_sum = 0
    prefix_sum_freq = defaultdict(int)
    for num in nums:
        curr_sum += num
        if curr_sum == target:
            count += 1

        count += prefix_sum_freq[curr_sum - target]
        prefix_sum_freq[curr_sum] += 1

    return count
