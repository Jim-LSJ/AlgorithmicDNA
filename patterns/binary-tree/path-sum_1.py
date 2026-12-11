def has_path_sum(root, target):
    def dfs(node, target):
        if not node:
            return False
        if not node.left and not node.right:
            return node.val == target

        left = dfs(node.left, target - node.val)
        right = dfs(node.right, target - node.val)
        return left or right

    return dfs(root, target)
