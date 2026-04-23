class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        '''
        total = 0
        result = []
        for i in len(nums):
            total += nums[i]
            result.append(total)
        return result
        '''
        # 1,2,3,4
        total = 0  # 10
        result = [] # 1, 3, 6, 10
        for i in range(len(nums)):
            total += nums[i] #
            result.append(total)
        return result
        