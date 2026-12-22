// Problem: Counting Bits
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/counting-bits/
// Solved on: 2026-12-22T06:31:43.762Z

class Solution:
    def countBits(self, n: int) -> list[int]:
        dp=[0]*(n+1)
        off=1
        dp[0]=0
        for i in range(1,n+1):
            if off*2==i:
                off=i
            dp[i]=dp[i-off]+1
        return dp
