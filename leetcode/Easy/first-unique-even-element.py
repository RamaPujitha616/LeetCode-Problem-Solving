// Problem: First Unique Even Element
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/first-unique-even-element/
// Solved on: 2026-12-22T17:51:31.789Z

class Solution:
    def firstUniqueEven(self, nums: list[int]) -> int:
        d={}
        for i in nums:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        for i in range(len(nums)):
            if d[nums[i]] == 1 and nums[i] % 2 == 0:
                return nums[i]

        return -1
        
            
        