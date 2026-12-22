class Solution:
    def rob(self, nums: list[int]) -> int:


        '''
        adjacent houses can't rob

        0, 1, n-1

        nums[0], max(nums[0],nums[1]),       max(rob[i-2]+nums[i], rob[i-1])


        '''


        two_back = 0

        one_back = 0

        n = len(nums)

        for i in range(n):
            two_back, one_back = one_back, max(two_back+nums[i], one_back)
        return one_back



        