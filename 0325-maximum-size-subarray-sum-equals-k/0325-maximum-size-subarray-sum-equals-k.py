class Solution:
    def maxSubArrayLen(self, nums: List[int], k: int) -> int:


        if len(nums) == 0:
            return 0

        presum = 0
        presum_index = {}
        presum_index[0] = -1
        result = 0
        for i in range(len(nums)):

            presum += nums[i]

            if (presum - k) in presum_index:
                result = max(result, i-presum_index[presum - k])
            if presum not in presum_index:
                presum_index[presum] = i
        return result
        