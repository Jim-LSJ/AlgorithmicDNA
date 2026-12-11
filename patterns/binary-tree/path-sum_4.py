import math


def max_path_sum(root):
    max_sum = -math.inf

    def dfs(node) -> int:  # return max_path_sum involving node and at most one child's path
        nonlocal max_sum
        if not node:
            return 0

        left = max(dfs(node.left), 0)
        right = max(dfs(node.right), 0)

        max_sum = max(max_sum, node.val + left + right)
        return node.val + max(left, right)

    dfs(root)
    return max_sum
