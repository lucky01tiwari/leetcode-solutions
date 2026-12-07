class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        i=1
        while i<len(nums):
            nums[i]= nums[i]+nums[i-1]  
            i+=1
        return nums