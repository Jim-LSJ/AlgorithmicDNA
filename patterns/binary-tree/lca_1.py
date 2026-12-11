def lowestCommonAncestor(node, p, q):
    if not node or node == p or node == q:
        return node

    left = lowestCommonAncestor(node.left, p, q)
    right = lowestCommonAncestor(node.right, p, q)

    if left and right:
        return node
    return left if left else right
