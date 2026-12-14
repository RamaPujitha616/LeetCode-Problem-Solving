// Problem: Single Number
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/single-number/
// Solved on: 2026-12-14T14:14:29.173Z

class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        d={}
        s=0
        for i in nums:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        for i in d:
            if d[i]==1:
                s=i
        return s

        