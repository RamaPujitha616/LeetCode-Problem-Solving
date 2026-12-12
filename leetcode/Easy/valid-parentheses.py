// Problem: Valid Parentheses
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python
// Verdict: Accepted
// URL: https://leetcode.com/problems/valid-parentheses/
// Solved on: 2026-12-12T12:27:17.788Z

class Solution(object):
    def isValid(self, s):
        lst = []
        for i in s:
            if i=='(':
                lst.append(')')
            elif i=='{':
                lst.append('}')
            elif i=='[':
                lst.append(']')
            else:
                if not lst or lst.pop()!=i:
                    return False
        return len(lst)==0