// Problem: Find First and Last Position of Element in Sorted Array
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/
// Solved on: 2026-12-12T12:11:15.579Z

class Solution(object):
    def searchRange(self, nums, x):
        l=0
        n=len(nums)
        r=n-1
        first=-1
        mid=0
        while( l<=r):
            mid=l+(r-l)//2
            if nums[mid]==x:
                first=mid
                r=mid-1
            elif nums[mid]<x:
                l=mid+1
            else:
                r=mid-1
        if first==-1:
            return [-1,-1]
        l=0
        r=n-1
        last=-1
        mid=0
        while(l<=r):
            mid=l+(r-l)//2
            if nums[mid]==x:
                last=mid
                l=mid+1
            elif nums[mid]<x:
                l=mid+1
            else:
                r=mid-1
       
        return [ first, last]