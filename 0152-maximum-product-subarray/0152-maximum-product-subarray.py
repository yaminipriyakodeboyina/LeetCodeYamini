class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        '''
        kadanes algo
        refresh or extend
        max_so_far = float("-inf")
        min_so_far = float("inf")
        for i in range(len(nums)):
            temp_max = max(max_so_far*nums[i],min_so_far*nums[i], nums[i])
            min_so_far = min(min_so_far*nums[i], max_so_far*nums[i], nums[i])
            max_so_far = temp_max
        return max_so_far

        '''

        max_so_far = nums[0]# 
        min_so_far = nums[0] #
        result = nums[0]
        for i in range(1, len(nums)): # 4
            temp_max = max(max_so_far*nums[i],min_so_far*nums[i], nums[i]) # 4 
            min_so_far = min(min_so_far*nums[i], max_so_far*nums[i], nums[i])# -48
            max_so_far = temp_max # 4
            result = max(result, max_so_far) # 6
        return result













        '''
        2, 3, -2, -4
        2, 6, -12, 48
        -48, -24, -8, 4

        Maximum Product Subarray
        max_so_far = nums[0]
        min_so_far = nums[0]
        ans = nums[0]
        for i in range(1, len(nums)):
            temp_max = max(nums[i], max_so_far * nums[i], min_so_far * nums[i])

            min_so_far = max(nums[i], min_so_far * nums[i], max_so_far * nums[i])
            max_so_far = temp_max

            ans = max(ans, max_so_far)
        return max

        '''

        # max_so_far = nums[0]
        # min_so_far = nums[0]
        # ans = nums[0]
        # for i in range(1, len(nums)):
        #     temp_max = max(nums[i], max_so_far * nums[i], min_so_far * nums[i])

        #     min_so_far = max(nums[i], min_so_far * nums[i], max_so_far * nums[i])
        #     max_so_far = temp_max

        #     ans = max(ans, max_so_far)
        # return ans
        


        max_so_far = nums[0]
        min_so_far = nums[0]
        result = max_so_far

        for i in range(1, len(nums)):
            tmp_max = max(nums[i], max_so_far*nums[i], min_so_far*nums[i])
            min_so_far = min(nums[i], min_so_far*nums[i], max_so_far*nums[i])
            max_so_far = tmp_max
            result = max(result, max_so_far)
        return result