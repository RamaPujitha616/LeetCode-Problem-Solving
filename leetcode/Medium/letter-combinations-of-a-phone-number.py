// Problem: Letter Combinations of a Phone Number
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/letter-combinations-of-a-phone-number/
// Solved on: 2027-01-01T17:12:52.887Z

class Solution:
    def letterCombinations(self, digit: str) -> list[str]:
        res=[]
        d={
            '2':'abc',
            '3':'def',
            '4':'ghi',
            '5':'jkl',
            '6':'mno',
            '7':'pqrs',
            '8':'tuv',
            '9':'wxyz'
        }
        def fun(i,curr_string):
            if len(curr_string)==len(digit):
                res.append(curr_string)
                return 
            for ch in d[digit[i]]:
                fun(i+1,curr_string+ch)
        if digit:
            fun(0,"")
        return res
            



        
        