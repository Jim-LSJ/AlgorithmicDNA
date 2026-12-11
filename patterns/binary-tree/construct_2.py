def build_tree_from_inorder_postorder(inorder, postorder, TreeNode):
    in_idx = {val: i for i, val in enumerate(inorder)}
    post_idx = len(postorder) - 1

    def dfs(left, right):
        nonlocal post_idx
        if left == right:
            return None

        val = postorder[post_idx]
        post_idx -= 1
        mid = in_idx[val]

        node = TreeNode(val)
        node.right = dfs(mid + 1, right)
        node.left = dfs(left, mid)
        return node

    return dfs(0, len(inorder))
