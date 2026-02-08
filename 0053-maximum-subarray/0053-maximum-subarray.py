class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        cur_subarray = nums[0]
        max_subarray = nums[0]
        for i in range(1,len(nums)):
            cur_subarray = max(cur_subarray+nums[i],nums[i])
            max_subarray = max(max_subarray, cur_subarray)
        return max_subarray
        

            