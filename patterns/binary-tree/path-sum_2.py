def all_path_sums(root, target):
    paths = []

    def dfs(node, prev_path, target):  # backtracking DFS
        if not node:
            return

        if not node.left and not node.right:
            if node.val == target:
                paths.append(prev_path + [node.val])
            return

        prev_path.append(node.val)
        dfs(node.left, prev_path, target - node.val)
        dfs(node.right, prev_path, target - node.val)
        prev_path.pop()

    dfs(root, [], target)
    return paths
