def tree_by_levels(node):
    def recurse(root, level, res):
        if len(res) <= level:
            res.append([])
        res[level].append(root.value)

        if root.left is not None:
            recurse(root.left, level + 1, res)
        if root.right is not None:
            recurse(root.right, level + 1, res)

    if node is None:
        return []
    lst = []
    recurse(node, 0, lst)
    flat_lst = sum(lst, [])
    return flat_lst
