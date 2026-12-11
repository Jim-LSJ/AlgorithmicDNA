def preorder(node):
    if not node:
        return
    print(node.val)
    preorder(node.left)
    preorder(node.right)


def preorder_iterative(node):
    if not node:
        return
    stack = [node]
    while stack:
        node = stack.pop()
        print(node.val)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
