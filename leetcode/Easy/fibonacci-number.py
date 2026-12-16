// Problem: Fibonacci Number
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python
// Verdict: Accepted
// URL: https://leetcode.com/problems/fibonacci-number/
// Solved on: 2026-12-16T07:07:20.848Z

class Solution(object):
    def fib(self, n):
        a=0
        b=1
        for i in range(n):
            a,b=b,a+b
            
        return a 
    
        