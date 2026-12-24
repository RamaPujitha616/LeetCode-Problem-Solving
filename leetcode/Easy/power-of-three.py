// Problem: Power of Three
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/power-of-three/
// Solved on: 2026-12-24T08:07:41.454Z

import math
class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        if n==1:
            return True
        if n<1:
            return False
        return self.isPowerOfThree(n/3)
        
        
        