class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        '''
        def recursion(target, i):
            if target == 0 and i == len(nums):
                return True
            elif i == len(nums):
                return False

            return recursion(target+nums[i], i+1) or recursion(target-nums[i], i+1)
        '''

        @cache
        def recursion(target_left, i):
            if target_left == 0 and i == len(nums):
                return 1
            elif i == len(nums):
                return 0

            return recursion(target_left+nums[i], i+1) + recursion(target_left-nums[i], i+1)
        
        return recursion(target,0)
        
        
        