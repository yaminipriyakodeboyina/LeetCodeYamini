class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        l = len(nums)
        missing = 0
        # for i in range(l+1):
        #     missing = missing ^ i
        for i in range(l):
            missing ^= (i ^ nums[i])
        
        return missing ^ l
        