// Problem: Minimum Deletions for At Most K Distinct Characters
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/
// Solved on: 2026-12-22T06:43:46.737Z

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        s=s.lower()
        d={}
        c=0
        for i in s:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        if len(d)<=k:
            return 0
        lst=sorted(d.values(),reverse=True)
        while len(lst) > k:
            c+=lst.pop()
 
            
        return c
