class Solution:
    def canJump(self, nums: list[int]) -> bool:
        l=0
        
        if len(nums)==1:
            return True

        for i in range(len(nums)):
            if i>l:
                return False
            l=max(l,i+nums[i])
        return True


        