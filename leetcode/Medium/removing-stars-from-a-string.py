// Problem: Removing Stars From a String
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/removing-stars-from-a-string/
// Solved on: 2026-12-14T06:22:21.055Z

class Solution:
    def removeStars(self, s: str) -> str:
        st=[]
        for i in s:
            if (i!='*'):
                st.append(i)
            else:
                st.pop()
        return (''.join(st))

        