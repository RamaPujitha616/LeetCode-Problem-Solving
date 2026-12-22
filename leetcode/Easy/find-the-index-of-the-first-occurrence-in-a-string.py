// Problem: Find the Index of the First Occurrence in a String
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/
// Solved on: 2026-12-22T16:42:11.566Z

class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        return haystack.find(needle)