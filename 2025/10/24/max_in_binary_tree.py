from binary_tree import Node

def max_in_binary_tree(self, root: Node) -> int:
    if root is None:
        return float('-inf')
    max_left_subtree = self.max_in_binary_tree(root.left)
    max_right_subtree = self.max_in_binary_tree(root.right)
    return max(max_left_subtree, max_right_subtree, root.data)