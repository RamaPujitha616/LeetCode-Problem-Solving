// Problem: Happy Number
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/happy-number/
// Solved on: 2026-12-26T17:50:49.685Z

class Solution:
    def isHappy(self, n: int) -> bool:
        if n==1 or n==7:
            return True
        if n<10:
            return False
        s=0
        while n>0:
            last=n%10
            s=s+last**2
            n=n//10
        if s==1:
            return True
        return self.isHappy(s)

        
        

         

        