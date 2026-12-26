// Problem: Find the Distance Value Between Two Arrays
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/find-the-distance-value-between-two-arrays/
// Solved on: 2026-12-26T17:52:32.247Z

class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        dist=0
        for i in range(len(arr1)):
            valid=True
            for j in range(len(arr2)):
                if abs(arr1[i]-arr2[j])<= d:
                    valid=False
                    break
            if valid:
                dist+=1
        return dist

        