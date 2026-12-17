// Problem: Print n to 1 Without Loop
// Platform: geeksforgeeks
// Language: unknown
// Verdict: Accepted
// URL: https://www.geeksforgeeks.org/problems/print-n-to-1-without-loop/1?source=explore
// Solved on: 2026-12-17T15:01:58.160Z

class Solution:
    def printNos(self, n: int) -> None:
        if n==0:
            return 
        
        print(n,end=" ")
        self.printNos(n-1)