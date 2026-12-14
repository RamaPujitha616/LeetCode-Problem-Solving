// Problem: Missing Number
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/missing-number/
// Solved on: 2026-12-14T15:01:10.830Z

class Solution:
    def missingNumber(self, n: list[int]) -> int:
        s=0
        t=len(n)
        s=t*(t+1)//2
        for i in n:
            s=s-i
        return s

        