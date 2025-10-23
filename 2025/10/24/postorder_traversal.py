def postorder_traversal(root, result: list = []):
    if root is None:
        return
    postorder_traversal(root.left, result)
    postorder_traversal(root.right, result)
    result.append(root.data)