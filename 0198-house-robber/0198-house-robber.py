class Solution:
    def rob(self, nums: List[int]) -> int:

        '''
        no two nei houses should be robbed
        maximum amount


        not sorted
        house None or 1house
        non negative
        1,2,3,4,5
        1,3,5
        2,4
        1,4


        0,1,2,3,4
        house0 = nums[0]
        house1 = max(house0, house1)
        house2 = max(house0+house2, house1)
        house5
        if nums == None:
            return None
        if len(nums)==1:
            return nums[0]
        house0 = nums[0]
        house1 = max(house0, nums[1])

        for i in range(2, len(nums)):
            house2=max(house0+nums[i], house1)
            house0 = house1
            house1 = house2
        return house1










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
        # if len(nums) == 1:
        #     return nums[0]
        # house1 = nums[0] # 2
        # house2 = max(house1,nums[1])

        # for i in range(2,len(nums)): # 4
        #     house3 = max(house1+nums[i], house2) # 12 
        #     house1 = house2 # 11
        #     house2 = house3 # 12
        # return house2


        #TC O(n) SC O(1)


        # if nums == None:
        #     return None
        # if len(nums)==1:
        #     return nums[0]
        # house0 = nums[0]
        # house1 = max(house0, nums[1])

        # for i in range(2, len(nums)):
        #     house2=max(house0+nums[i], house1)
        #     house0 = house1
        #     house1 = house2
        # return house1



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

        if len(nums) == 0:
            return 0
        elif len(nums) <= 2:
            return max(nums)
        house1 = nums[0]
        house2 = max(nums[0], nums[1])

        for i in range(2, len(nums)):
            
            tmp = max(house1+nums[i], house2)
            house1= house2
            house2=tmp
        return house2

            