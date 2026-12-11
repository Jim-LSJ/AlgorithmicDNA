import random


def quick_select_two_part(nums, k):
    def swap(i, j):
        nums[i], nums[j] = nums[j], nums[i]

    def partition(left, right):
        random_idx = random.randint(left, right)
        swap(random_idx, right)  # move to rightmost

        pivot_value = nums[right]
        pivot_idx = left
        for i in range(left, right):
            if nums[i] < pivot_value:
                swap(i, pivot_idx)
                pivot_idx += 1

        swap(pivot_idx, right)
        return pivot_idx  # pivot_value = nums[pivot_idx]

    target = k - 1
    left, right = 0, len(nums) - 1
    while left <= right:
        pivot_idx = partition(left, right)
        if pivot_idx == target:
            return nums[pivot_idx]
        elif pivot_idx < target:
            left = pivot_idx + 1
        else:
            right = pivot_idx - 1
