class Solution:
    def maxProduct(self, nums: List[int]) -> int:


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