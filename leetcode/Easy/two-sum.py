// Problem: Two Sum
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/two-sum/
// Solved on: 2026-12-22T07:32:13.373Z

class Solution:
    def twoSum(self, arr: list[int], target: int) -> list[int]:
        seen = {}
        for i in range(len(arr)):
            needed = target - arr[i]
            if needed in seen:
                return [seen[needed],i]
            seen[arr[i]]=i
        return []
            
                
                    

        