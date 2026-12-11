from collections import defaultdict


def path_sum_prefix(root, target):
    count = 0
    prefix_sum_freq = defaultdict(int)

    def dfs(node, prev_sum, target):
        nonlocal count
        if not node:
            return
        curr_sum = prev_sum + node.val
        if curr_sum == target:
            count += 1
        count += prefix_sum_freq[curr_sum - target]
        prefix_sum_freq[curr_sum] += 1
        dfs(node.left, curr_sum, target)
        dfs(node.right, curr_sum, target)
        prefix_sum_freq[curr_sum] -= 1

    dfs(root, 0, target)
    return count
