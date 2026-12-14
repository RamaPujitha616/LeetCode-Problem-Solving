// Problem: Smallest Number With All Set Bits
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/smallest-number-with-all-set-bits/
// Solved on: 2026-12-14T17:20:28.625Z

class Solution:
    def smallestNumber(self, n: int) -> int:
        x = 1
        while x < n:
            x = (x << 1) | 1

        return x
            
        