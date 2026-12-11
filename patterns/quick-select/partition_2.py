import random


def quick_select_three_part(nums, k):
    def swap(i, j):
        nums[i], nums[j] = nums[j], nums[i]

    def partition(left, right):
        random_idx = random.randint(left, right)
        swap(random_idx, right)  # move to rightmost

        pivot_value = nums[right]
        lt_idx, i, gt_idx = left, left, right
        while i <= gt_idx:
            if nums[i] < pivot_value:
                swap(i, lt_idx)
                i, lt_idx = i + 1, lt_idx + 1
            elif nums[i] > pivot_value:
                swap(i, gt_idx)
                gt_idx -= 1
            else:
                i += 1

        return lt_idx, gt_idx

    target = k - 1
    left, right = 0, len(nums) - 1
    while left <= right:
        lt_idx, gt_idx = partition(left, right)
        if lt_idx > target:
            right = lt_idx - 1
        elif gt_idx < target:
            left = gt_idx + 1
        else:
            return nums[lt_idx]
