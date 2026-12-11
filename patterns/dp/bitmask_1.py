from functools import lru_cache
import math


def bitmask_dp(nums, compute_cost):
    n = len(nums)

    @lru_cache(None)
    def dp(used_mask, curr_idx):
        # termination condition
        if used_mask == ((1 << n) - 1):
            return 0

        curr_cost = compute_cost(curr_idx)
        min_cost = math.inf
        for i in range(curr_idx + 1, len(nums)):
            if used_mask & (1 << i) == 0:  # not used
                suffix_cost = dp(used_mask | (1 << i), i)
                min_cost = min(min_cost, suffix_cost)
        return min_cost + curr_cost

    return dp(0, -1)
