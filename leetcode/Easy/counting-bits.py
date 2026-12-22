// Problem: Counting Bits
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/counting-bits/
// Solved on: 2026-12-22T06:04:49.805Z

class Solution:
    def countBits(self, n: int) -> list[int]:
        
        l=[]
        for i in range(n+1):
            c=0
            while i:
                if i%2==1:
                    c+=1
                i=i//2
            l.append(c)
        return l