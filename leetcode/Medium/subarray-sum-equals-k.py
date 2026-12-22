// Problem: Subarray Sum Equals K
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/subarray-sum-equals-k/
// Solved on: 2026-12-22T17:36:09.817Z

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        c = 0
        s = 0
        d = {0: 1}
        
        for num in nums:
            s += num
            if (s - k) in d:
                c += d[s - k]
            
            if s in d:
                d[s] += 1
            else:
                d[s] = 1
                
        return c
        