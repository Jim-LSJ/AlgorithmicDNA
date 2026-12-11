def lca_deepest(root):
    def lcaDeepestLeaves(node):  # return (depth, node)
        if not node:
            return 0, None

        left = lcaDeepestLeaves(node.left)
        right = lcaDeepestLeaves(node.right)

        if left[0] > right[0]:
            return left[0] + 1, left[1]
        elif left[0] < right[0]:
            return right[0] + 1, right[1]
        else:
            return left[0] + 1, node

    return lcaDeepestLeaves(root)[1]
