// Problem: Two Sum
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/two-sum/
// Solved on: 2026-12-22T07:19:38.887Z

class Solution:
    def twoSum(self, arr: list[int], target: int) -> list[int]:
        for i in range(len(arr)):
            for j in range(i+1,len(arr)):
                if arr[i]+arr[j]==target:
                    return[i,j]
            
                
                    

        