// Problem: Next Greater Element I
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/next-greater-element-i/
// Solved on: 2026-12-14T09:58:54.931Z

class Solution:
    def nextGreaterElement(self, nums1: list[int], a: list[int]) -> list[int]:
        st=[]
        d={}
        c=[]
        for i in range(len(a)-1,-1,-1):
            while(st and st[-1]<=a[i]):
                st.pop()
            if len(st)==0:
                d[a[i]]=-1
                st.append(a[i])
            if st[-1]>a[i]:
                d[a[i]]=st[-1]
                st.append(a[i])
            else:
                d[a[i]]=-1
                st.append(a[i])
        for i in nums1:
            c.append(d[i])
        return c