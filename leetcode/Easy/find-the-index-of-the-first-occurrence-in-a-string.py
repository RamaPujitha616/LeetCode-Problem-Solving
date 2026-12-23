// Problem: Find the Index of the First Occurrence in a String
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/
// Solved on: 2026-12-23T15:29:50.731Z

class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        m=len(needle)
        n=len(haystack)
        i=0
        j=0
        if m==0:
            return 0
        while i<n:
            if haystack[i]==needle[j]:
                i+=1
                j+=1
                if j==m:
                    return i-j
            else:
                i=i-j+1
                j=0
        return -1
        