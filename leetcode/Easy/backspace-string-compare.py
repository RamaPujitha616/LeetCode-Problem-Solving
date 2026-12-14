// Problem: Backspace String Compare
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/backspace-string-compare/
// Solved on: 2026-12-14T07:14:01.035Z

class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        st=[]
        for i in s:
            if i!='#':
                st.append(i)
            elif i=='#'and len(st)>0:
                st.pop()
        stt=[]
        for i in t:
            if i!='#':
                stt.append(i)
            elif i=='#'and len(stt)>0:
                stt.pop()
        if st==stt:
            return True
        else:
            return False
        