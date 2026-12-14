// Problem: Sum of Values at Indices With K Set Bits
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/sum-of-values-at-indices-with-k-set-bits/
// Solved on: 2026-12-14T17:10:34.758Z

class Solution:
    def sumIndicesWithKSetBits(self, n: List[int], k: int) -> int:
        s=0
        c=0
        lst=[]
        for i in range(len(n)):
            a=i
            c=0
            while(a>0):

                a=a & (a-1)
                c=c+1
            
            if c==k:
                lst.append(n[i])
        for x in lst:
            s=s+x

        return s
            
            
                


        