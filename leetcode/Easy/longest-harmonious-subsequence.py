// Problem: Longest Harmonious Subsequence
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python
// Verdict: Accepted
// URL: https://leetcode.com/problems/longest-harmonious-subsequence/
// Solved on: 2026-12-22T17:00:21.779Z

class Solution(object):
    def findLHS(self, nums):
        d={}
        m=0
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        b=sorted(d.keys())
        for i in range(1,len(b)):
            if b[i]-b[i-1]==1:
                s=d[b[i]]+d[b[i-1]]
                m=max(s,m)
        return m


