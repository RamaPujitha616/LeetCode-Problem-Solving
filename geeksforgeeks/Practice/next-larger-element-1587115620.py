// Problem: Next Greater Element
// Platform: geeksforgeeks
// Language: unknown
// Verdict: Accepted
// URL: https://www.geeksforgeeks.org/problems/next-larger-element-1587115620/1
// Solved on: 2026-12-14T13:45:38.363Z

class Solution:
    def nextLargerElement(self, arr):
        res=[0 for i in range(len(arr))]
        st=[]
        for i in range(len(arr)-1,-1,-1):
          while(st and st[-1]<=arr[i]):
            st.pop()
          if len(st)==0:
            res[i]=-1
            st.append(arr[i])
          if st[-1]>arr[i]:
            res[i]=st[-1]
            st.append(arr[i])
          else:
            res[i]=-1
            st.append(arr[i])
        return(((res)))