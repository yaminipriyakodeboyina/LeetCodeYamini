class Solution:
    def canJump(self, nums: List[int]) -> bool:
        '''
        farthest = 0

        for i in range(len(nums)):
            farthest = max(nums[i], farthest)
            if farthest >= len(nums)-1:
                return True
            elif farthest <= 0:
                return False
        
        '''

        farthest = 0

        for i in range(len(nums)):
            farthest = max(nums[i], farthest-1)
            if farthest >= len(nums)-1-i:
                return True
            elif farthest <= 0:
                return False
