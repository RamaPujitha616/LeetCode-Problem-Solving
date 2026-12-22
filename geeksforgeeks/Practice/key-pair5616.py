// Problem: Two Sum - Pair with Given Sum
// Platform: geeksforgeeks
// Language: unknown
// Verdict: Accepted
// URL: https://www.geeksforgeeks.org/problems/key-pair5616/1
// Solved on: 2026-12-22T07:24:25.762Z

class Solution:
    def twoSum(self, arr, target):
        seen = set()
        for num in arr:
            needed = target - num
            if needed in seen:
                return True
            seen.add(num)
        return False
