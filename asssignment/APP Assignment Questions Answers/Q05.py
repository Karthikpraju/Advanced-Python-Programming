# Question 5: Balanced Binary Tree
# Question
# Given a binary tree, determine if it is height-balanced.
# Constraints:
#    The number of nodes in the tree is in the range [0, 5000].
#    -10⁴ <= Node.val <= 10⁴
# Example 1: root = [3, 9, 20, null, null, 15, 7] → true
# Example 2: root = [1, 2, 2, 3, 3, null, null, 4, 4] → false
# Example 3: root = [4] → true

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right







def isBalanced(root):
    def check_height(node):
        if not node:
            return 0
        left_h = check_height(node.left)
        if left_h == -1:
            return -1
        right_h = check_height(node.right)
        if right_h == -1:
            return -1
        if abs(left_h - right_h) > 1:
            return -1
        return 1 + max(left_h, right_h)

     return check_height(root) != -1
