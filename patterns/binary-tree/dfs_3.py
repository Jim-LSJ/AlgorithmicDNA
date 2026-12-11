def postorder(node):
    if not node:
        return
    postorder(node.left)
    postorder(node.right)
    print(node.val)


def postorder_iterative(node):
    if not node:
        return

    stack1 = [node]
    stack2 = []
    while stack1:
        curr = stack1.pop()
        stack2.append(curr)
        if curr.left:
            stack1.append(curr.left)
        if curr.right:
            stack1.append(curr.right)
    while stack2:
        print(stack2.pop().val)
