# Pre-order traversal
def pre_order(node):
    def recurse(root, arr = []):
        arr.append(root.data)
        if root.left is not None:
            arr = recurse(root.left, arr)
        if root.right is not None:
            arr = recurse(root.right, arr)
        return arr

    if node is None:
        return []
    res = recurse(node)
    return res

# In-order traversal
def in_order(node):
    def recurse(root, arr = []):
        if root.left is not None:
            arr = recurse(root.left, arr)
        arr.append(root.data)
        if root.right is not None:
            arr = recurse(root.right, arr)
        return arr

    if node is None:
        return []
    res = recurse(node)
    return res

# Post-order traversal
def post_order(node):
    def recurse(root, arr = []):
        if root.left is not None:
            arr = recurse(root.left, arr)
        if root.right is not None:
            arr = recurse(root.right, arr)
        arr.append(root.data)
        return arr

    if node is None:
        return []
    res = recurse(node)
    return res
