// Problem: Java Solution
// Platform: geeksforgeeks
// Language: unknown
// Verdict: Accepted
// URL: https://www.geeksforgeeks.org/problems/minimum-distinct-ids3251/1
// Solved on: 2026-12-22T06:59:58.035Z

class Solution:
    def distinctIds(self, arr, m):
        d={}
        c=0
        for i in arr:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1

        lst=sorted(d.values(),reverse=True)
        while lst and m >= lst[-1]:
            m -= lst.pop()

        return len(lst)
        
        