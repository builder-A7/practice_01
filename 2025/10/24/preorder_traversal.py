def preorder_traversal(root, result: list = []):
    if root is None:
        return
    result.append(root.data)
    preorder_traversal(root.left, result)
    preorder_traversal(root.right, result)