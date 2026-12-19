// Problem: Symmetric Tree
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/symmetric-tree/
// Solved on: 2026-12-19T04:35:26.858Z

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        def fun(left,right):
            if left is None and right is None:
                return True
            if left is None or right is None:
                return False 
    
            if left.val!=right.val:
                return False

            return fun(left.left,right.right) and fun(left.right,right.left)
        return fun(root.left,root.right)

            
            



        