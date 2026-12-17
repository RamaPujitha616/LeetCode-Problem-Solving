// Problem: Power Using Recursion
// Platform: geeksforgeeks
// Language: unknown
// Verdict: Accepted
// URL: https://www.geeksforgeeks.org/problems/power-using-recursion/1?source=explore
// Solved on: 2026-12-17T15:15:55.957Z

class Solution:
    def recursivePower(self, n: int, p: int) -> int:
        # code here
        if p==0:
            return 1
        return n*self.recursivePower(n,p-1)
        