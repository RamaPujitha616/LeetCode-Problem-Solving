// Problem: Move Zeroes
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/move-zeroes/
// Solved on: 2026-12-26T17:51:40.454Z

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        l=0
        r=0
        if len(nums)<=1:
            return 
        while r<len(nums) :
            if nums[r]!=0:
                nums[l],nums[r]=nums[r],nums[l]
                l+=1
 
            r+=1

            


        
        