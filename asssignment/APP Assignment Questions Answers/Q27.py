# Question 27: Invert Binary Tree
# Question
# Given the root of a binary tree, invert the tree, and return its root.
# Constraints: 0 <= number of nodes <= 100, -100 <= Node.val <= 100
# Example 1: root = [4,2,7,1,3,6,9] → [4,7,2,9,6,3,1]
# Example 2: root = [2,1,3] → [2,3,1]

def invertTree(root):
    if not root:
        return None
    root.left, root.right = invertTree(root.right), invertTree(root.left)
    return root
