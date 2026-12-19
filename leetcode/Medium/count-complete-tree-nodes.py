// Problem: Count Complete Tree Nodes
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/count-complete-tree-nodes/
// Solved on: 2026-12-19T05:44:18.405Z

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countNodes(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        left_h = 0
        curr = root
        while curr:
            left_h += 1
            curr = curr.left
        right_h = 0
        curr = root
        while curr:
            right_h += 1
            curr = curr.right
        if left_h == right_h:
            return (1 << left_h) - 1  
        return 1 + self.countNodes(root.left) + self.countNodes(root.right)



        