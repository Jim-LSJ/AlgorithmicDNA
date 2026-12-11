def inorder(node):
    if not node:
        return
    inorder(node.left)
    print(node.val)
    inorder(node.right)


def inorder_iterative(node):
    if not node:
        return
    stack = []
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        print(node.val)
        node = node.right
