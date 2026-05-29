class Solution:
    def rob(self, nums: List[int]) -> int:

        '''
        housse0 = 1
        house1 = 2
        house2 = max(1+3 or 2)
        house 3 = max(house2, house1+1)

        house1 = nums[0]
        house2 = nums[1]

        for i in range(2,len(nums)):
            house3 = max(house1+nums[i], house2)
            house1 = house2
            house2 = house3
        return house2
        '''
        # REBOCTT
        if len(nums) == 1:
            return nums[0]
        house1 = nums[0] # 2
        house2 = max(house1,nums[1])

        for i in range(2,len(nums)): # 4
            house3 = max(house1+nums[i], house2) # 12 
            house1 = house2 # 11
            house2 = house3 # 12
        return house2
        #TC



        # n= len(nums)
        # if n == 1:
        #     return nums[0]
        # elif n == 2:
        #     return max(nums[0], nums[1])

        # dp2 = nums[0]
        # dp1 = max(nums[0],nums[1])

        # for i in range(2, n):
        #     dp1,dp2 = max(nums[i] + dp2, dp1),dp1
        #     # dp2= dp1
        #     # dp1= tmp
        # return dp1
        
            


            
        # dp1 = nums[0]
        # dp2 = max(nums[0], nums[1])
        # for i in range(2, len(nums)):
        #     dp3 = max(dp2, nums[i]+dp1)
        #     dp1 = dp2
        #     dp2 = dp3
        # return dp2

            