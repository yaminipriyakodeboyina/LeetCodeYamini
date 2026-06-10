class Solution:
    def canPartition(self, nums: List[int]) -> bool:

        
        def recursion(total_left, i):
            if total_left < 0:
                return False
            elif total_left == 0:
                return True
            elif i == len(nums):
                return False

            if (total_left, i) in memo:
                return memo[(total_left, i)]
            
            memo[(total_left, i)] = recursion(total_left, i+1) or recursion(total_left-nums[i], i+1)
            return memo[(total_left, i)]
        
        if sum(nums)%2 != 0:
            return False
        total_left = sum(nums)//2
        memo = {}
        return recursion(total_left,0)

        