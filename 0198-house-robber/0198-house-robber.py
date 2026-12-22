class Solution:
    def rob(self, nums: list[int]) -> int:


        '''
        adjacent houses can't rob

        0, 1, n-1

        nums[0], max(nums[0],nums[1]),       max(rob[i-2]+nums[i], rob[i-1])


        '''
        n = len(nums)
        if n == 0:
            return 0
        elif n == 1:
            return nums[0]
        
        a = nums[0]
        
        b = max(nums[0], nums[1])

        

        for i in range(2, n):
            c =  max(a+nums[i], b)

            a = b
            b = c

        return b



        