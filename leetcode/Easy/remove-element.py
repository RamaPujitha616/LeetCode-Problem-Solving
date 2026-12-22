// Problem: Remove Element
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/remove-element/
// Solved on: 2026-12-22T08:41:01.175Z

class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        k=0
        for i in range(len(nums)):
            if nums[i]!=val:
                nums[k] = nums[i]
                k += 1
        return k
                

