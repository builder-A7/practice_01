# expectation, faith idea ->
def count_nodes(self, root) -> int:
    if root is None:
        return 0
    left_subtree_count = self.count_nodes(root.left)
    right_subtree_count = self.count_nodes(root.right)
    return 1 + left_subtree_count + right_subtree_count