def sum_in_tree(self, node):
    if node is None:
        return 0
    return node.data + self.sum_in_tree(node.left) + self.sum_in_tree(node.right)
