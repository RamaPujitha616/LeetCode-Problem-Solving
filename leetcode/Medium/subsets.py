// Problem: Subsets
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/subsets/
// Solved on: 2026-12-20T17:27:28.590Z

class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res=[]
        curr=[]
        def fun(i,curr):
            if i==len(nums):
                res.append(curr[:])
                return
            curr.append(nums[i])
            fun(i+1,curr)
            curr.pop()
            fun(i+1,curr)
        fun(0,curr)
        return res

        
        