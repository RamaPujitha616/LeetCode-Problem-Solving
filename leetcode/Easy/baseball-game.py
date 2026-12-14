// Problem: Baseball Game
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python
// Verdict: Accepted
// URL: https://leetcode.com/problems/baseball-game/
// Solved on: 2026-12-14T17:21:12.757Z

class Solution(object):
    def calPoints(self, op):
        lst=[]
        for i in range(len(op)):
            if op[i]=="+":
                lst.append(lst[-1]+lst[-2])
            elif op[i]=='C':
                lst.pop()
            elif op[i]=='D':
                lst.append(2*(lst[-1]))
            else:
                lst.append(int(op[i]))
            
        return sum(lst)
            



            
        