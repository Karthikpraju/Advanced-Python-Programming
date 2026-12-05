# Question 10: Kth Smallest Element in a BST
# Question
# Given the root of a binary search tree, and an integer k, return the kᵗʰ smallest value (1-indexed) of
# all the values of the nodes in the tree.
# Constraints: 1 <= k <= n <= 10⁴ , 0 <= Node.val <= 10⁴
# Example 1: root = [8, 3, 10, 1, 6, null, 14, null, null, 4, 7, 13], k = 5 →
# Output: 7
# Example 2: root = [5,3,6,2,4,null,null,1], k = 3 → Output: 3

def kthSmallest(root, k):
    stack = []
    curr = root

     while curr or stack:
         while curr:
             stack.append(curr)
             curr = curr.left
         curr = stack.pop()
         k -= 1
         if k == 0:
             return curr.val
         curr = curr.right
