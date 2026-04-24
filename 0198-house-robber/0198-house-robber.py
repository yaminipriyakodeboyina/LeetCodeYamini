class Solution:
    def rob(self, nums: List[int]) -> int:
        n= len(nums)
        if n == 1:
            return nums[0]
        # elif n == 2:
        #     return max(nums[0], nums[1])

        # dp2 = nums[0]
        # dp1 = max(nums[0],nums[1])

        # for i in range(2, n):
        #     dp1,dp2 = max(nums[i] + dp2, dp1),dp1
        #     # dp2= dp1
        #     # dp1= tmp
        # return dp1
        
            


            
        dp1 = nums[0]
        dp2 = max(nums[0], nums[1])
        for i in range(2, len(nums)):
            dp3 = max(dp2, nums[i]+dp1)
            dp1 = dp2
            dp2 = dp3
        return dp2

            