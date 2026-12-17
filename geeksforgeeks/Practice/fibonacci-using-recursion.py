// Problem: Easy Java Solution:   TC: O(2^n), SC: O(n)class Solution {    static int nthFibonacci(int n) {        // code here         if(n==0 || n==1) {            return n;        }        int fnm1 = nthFibonacci(n-1);        int fnm2 = nthFibonacci(n-2);        return fnm1 + fnm2;    }}#kmpro
// Platform: geeksforgeeks
// Language: unknown
// Verdict: Accepted
// URL: https://www.geeksforgeeks.org/problems/fibonacci-using-recursion/1?source=explore
// Solved on: 2026-12-17T15:12:21.568Z

class Solution:
    def nthFibonacci(self, n):
        # Code here

        if n == 0:
            return 0

        if n == 1:
            return 1

        res= self.nthFibonacci(n-1)+self.nthFibonacci(n-2)
        return (res)

        
    