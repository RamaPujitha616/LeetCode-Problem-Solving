// Problem: Validate Binary Search Tree
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/validate-binary-search-tree/
// Solved on: 2026-12-19T06:51:18.881Z

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        l = []
        
        def inorder(root):
            if root is None:
                return
            inorder(root.left)
            l.append(root.val)
            inorder(root.right)
            
        def fun(l):
            for i in range(1, len(l)):
                if l[i] <= l[i - 1]:
                    return False
            return True
            
        inorder(root)
        return fun(l)



        

        