def build_tree_from_preorder_inorder(preorder, inorder, TreeNode):
    in_idx = {val: i for i, val in enumerate(inorder)}
    pre_idx = 0

    def dfs(left, right):
        nonlocal pre_idx
        if left == right:
            return None

        val = preorder[pre_idx]
        pre_idx += 1
        mid = in_idx[val]

        node = TreeNode(val)
        node.left = dfs(left, mid)
        node.right = dfs(mid + 1, right)
        return node

    return dfs(0, len(inorder))
