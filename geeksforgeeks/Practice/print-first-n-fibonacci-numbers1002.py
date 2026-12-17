// Problem: First n Fibonacci using Recursion
// Platform: geeksforgeeks
// Language: unknown
// Verdict: Accepted
// URL: https://www.geeksforgeeks.org/problems/print-first-n-fibonacci-numbers1002/1?source=explore
// Solved on: 2026-12-17T14:57:02.197Z

class Solution:
    def fibonacciNumbers(self, n: int) -> list[int]:
        if n <= 0:
            return []

        if n == 1:
            return [0]

        if n == 2:
            return [0, 1]

        lst = self.fibonacciNumbers(n-1)
        res = lst[-1] + lst[-2]
        lst.append(res)

        return lst