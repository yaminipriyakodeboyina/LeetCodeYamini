class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        '''


        1, -2, 3 , -1, 4


        iterate ovef the nums:
            sum
            if sum < nums[i]:
                sum = nums[i]

            max_sum = max(sum, max_sum)


        '''
        # n = len(nums)
        # total = 0
        # result = float("-inf")
        # for i in range(n):
        #     total += nums[i]

        #     if total < nums[i]:
        #         total = nums[i]
        #     result = max(result, total)
        # return result



        curr_subarray = nums[0]
        max_subarray = nums[0]
        n = len(nums)

        for i in range(1,n):
            curr_subarray = max(curr_subarray+nums[i], nums[i])
            max_subarray = max(max_subarray, curr_subarray)
        return max_subarray
        













        # cur_subarray = nums[0]
        # max_subarray = nums[0]
        # for i in range(1,len(nums)):
        #     cur_subarray = max(cur_subarray+nums[i],nums[i])
        #     max_subarray = max(max_subarray, cur_subarray)
        # return max_subarray
        

            