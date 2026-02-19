class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        if len(nums)==1:
            return 0
        for i in range(len(nums)):
            if i-1==-1  and nums[i+1] <nums[i]:
                return i
            elif i+1==len(nums) and nums[i-1] <nums[i]:
                return i
            elif nums[i-1] < nums[i] > nums[i+1]:
                    return i
        return -1

        