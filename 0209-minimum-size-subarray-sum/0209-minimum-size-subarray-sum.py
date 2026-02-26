class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        if len(nums) < 1:
            return 0
        i = 0 
        j = 0
        s = 0
        result = float("inf")

        while j < len(nums):
            s += nums[j]
            if s >= target:
                while s >= target:
                    result = min(result, j-i+1)
                    s -= nums[i]
                    i += 1
            j += 1
        return 0 if result == float("inf") else result
            
                

        