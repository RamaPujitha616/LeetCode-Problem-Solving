// Problem: Power of Two
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/power-of-two/
// Solved on: 2026-12-14T14:52:08.821Z

class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if n<=0:
            return False
        if n&n-1==0:
            return True
        else:
            return False
        