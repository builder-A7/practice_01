from binary_tree import Node
from sum_in_tree import sum_in_tree

def is_sum_tree(self, node: Node) -> bool:
    # Tricky Base Case - Condition_2
    if node is None or (node.left is None and node.right is None):
        return True
    
    left_subtree_sum = self.sum_in_tree(node.left)
    right_subtree_sum = self.sum_in_tree(node.right)

    return (node.data == left_subtree_sum + right_subtree_sum) and \
              self.is_sum_tree(node.left) and \
                self.is_sum_tree(node.right)