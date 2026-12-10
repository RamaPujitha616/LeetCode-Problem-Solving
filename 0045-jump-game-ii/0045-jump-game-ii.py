class Solution:
    def jump(self, nums: list[int]) -> int:
        t=nums[0]
        l=0
        mx=0
        j=1
        if t==0:
            return 0 
        for i in range(len(nums)-1):
            long=max(mx,i+nums[i])
            mx=long
            if i==l:
                j+=1
                l=mx
        return j-1
        