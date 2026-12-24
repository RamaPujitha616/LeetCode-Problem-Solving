// Problem: Power of Two
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/power-of-two/
// Solved on: 2026-12-24T04:36:49.339Z

class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if n<=0:
            return False
        if n&n-1==0:
            return True
        else:
            return False
        