// Problem: Number of 1 Bits
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/number-of-1-bits/
// Solved on: 2026-12-14T14:34:02.933Z

class Solution:
    def hammingWeight(self, n: int) -> int:
        c=0
        while n>0:
            n=n&(n-1)
            c+=1
        return c

        