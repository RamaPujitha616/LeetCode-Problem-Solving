// Problem: Single Element in a Sorted Array
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/single-element-in-a-sorted-array/
// Solved on: 2026-12-24T09:02:14.800Z

class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        j=1
        if len(nums)==1:
            return nums[0]
        for i in range(0,len(nums),2):
            if j<len(nums) and nums[i]==nums[j]:
                j+=2
            else:
                return nums[i]


        