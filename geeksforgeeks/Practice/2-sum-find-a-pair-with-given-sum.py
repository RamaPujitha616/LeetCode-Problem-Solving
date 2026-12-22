// Problem: 2 Sum - Find a pair with given sum
// Platform: geeksforgeeks
// Language: unknown
// Verdict: Accepted
// URL: https://www.geeksforgeeks.org/problems/2-sum-find-a-pair-with-given-sum/1
// Solved on: 2026-12-22T08:48:41.819Z

class Solution:
    # Complete the below function
    def twoSum(self,arr, target):
        seen = {}
        for i in range(len(arr)):
            needed = target - arr[i]
            if needed in seen:
                return [needed,arr[i]]
            seen[arr[i]]=i
        return []
                    
        