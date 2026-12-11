import bisect


def build_bst_from_preorder(preorder, TreeNode):
    def dfs(preorder, left, right):
        if left == right:
            return None

        node = TreeNode(preorder[left])
        gt_idx = bisect.bisect_right(preorder, node.val, lo=left + 1, hi=right)
        node.left = dfs(preorder, left + 1, gt_idx)
        node.right = dfs(preorder, gt_idx, right)
        return node

    return dfs(preorder, 0, len(preorder))
