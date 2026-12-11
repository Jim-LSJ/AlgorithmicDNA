def tree_bfs_levels(root):
    levels = []
    level = [root]
    while level:
        levels.append(level)
        next_level = []
        for node in level:
            if node.left:
                next_level.append(node.left)
            if node.right:
                next_level.append(node.right)
        level = next_level

    return levels
