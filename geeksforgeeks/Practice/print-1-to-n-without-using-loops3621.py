// Problem: 1 to n Without Loop
// Platform: geeksforgeeks
// Language: unknown
// Verdict: Accepted
// URL: https://www.geeksforgeeks.org/problems/print-1-to-n-without-using-loops3621/1?source=explore
// Solved on: 2026-12-17T14:39:03.079Z

class Solution:
    def printTillN(self, n):
        i=1
        if n==0:
            return 
        
        self.printTillN(n-1)
        print(n,end=" ")
    
    	