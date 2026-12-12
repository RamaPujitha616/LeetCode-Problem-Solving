// Problem: Find First and Last Position of Element in Sorted Array
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python
// Verdict: Accepted
// URL: https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/
// Solved on: 2026-12-12T12:10:48.891Z

class Solution(object):
    def searchRange(self, nums, target):
        l=0
        f=0
        res=-1
        re=-1
        h=len(nums)-1
        while(l<=h):
            m=(l+h)//2
            if(nums[m]==target):
                f=1
                l=m+1
            elif (nums[m]<target):
                l=m+1
            else:
                h=m-1
        if f==1:
            r=h
        l=0
        h=len(nums)-1
        while(l<=h):
            m=(l+h)//2
            if(nums[m]==target):
                f=1
                h=m-1
                res=m
            elif (nums[m]<target):
                l=m+1
            else:
                h=m-1
        if f==1:
            return(res,r)
        else:
            return(-1,-1)
    

        