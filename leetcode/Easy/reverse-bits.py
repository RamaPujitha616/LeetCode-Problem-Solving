// Problem: Reverse Bits
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/reverse-bits/
// Solved on: 2026-12-14T17:33:48.982Z

class Solution:
    def reverseBits(self, n: int) -> int:
        res=0
        for i in range(32):
            res = (res << 1) | n & 1
            n = n >> 1

        return res
