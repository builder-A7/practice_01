def height(self, root):
    if root is None:
        return 0        # 0 for node based, -1 for edge based.
    left_subtree_height = self.height(root.left)
    right_subtree_height = self.height(root.right)
    return max(left_subtree_height, right_subtree_height) + 1
