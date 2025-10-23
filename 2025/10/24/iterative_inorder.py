def inorder(self, node):
    ans = []
    stack = []
    current = node

    # Logical Reasoning: derive this Condition! (DRY RUN on Paper - Test Case)
    while current is not None or len(stack) > 0:
        # Travel till the left most node.
        while current is not None:
            stack.append(current)
            current = current.left
        
        # at this point, current.left is None, left child does not exist. It is a LEAF.

        # take out the Top of Stack (implemented as Py List). So, remove from right.
        
        # Stack implemented as Py List: Rotate by 90 degrees, the standard stack.
        # Insert and remove from the back, the right side end.
        current = stack.pop()
        ans.append(current.data)

        # Now, visit the right subtree.
        current = current.right
    
    return ans