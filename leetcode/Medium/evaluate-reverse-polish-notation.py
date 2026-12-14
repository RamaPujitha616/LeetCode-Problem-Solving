// Problem: Evaluate Reverse Polish Notation
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/evaluate-reverse-polish-notation/
// Solved on: 2026-12-14T17:44:46.917Z

class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        st=[]
        for i in tokens:
            if i not in ["+", "-", "*", "/"]:
                st.append(int(i))
            else:
                u= st.pop()
                v = st.pop()
                if i == "+":
                    st.append(v + u)
                elif i == "-":
                    st.append(v- u)
                elif i == "*":
                    st.append(v * u)
                else:
                    st.append(int(v/ u))

        return st[-1]