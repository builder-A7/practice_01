def inorder_traversal(root, result: list = []):
    if root is None:
        return
    inorder_traversal(root.left, result)
    result.append(root.data)
    inorder_traversal(root.right, result)