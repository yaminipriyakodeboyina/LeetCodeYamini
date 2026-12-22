class Solution:
    def rob(self, nums: list[int]) -> int:
        

        '''

        0, n-2

        1, n-1


        '''


        def getMax(start, end): # end is exclusive

            two_back = 0

            one_back = 0

            for i in range(start, end):
                two_back, one_back = one_back, max(two_back+nums[i], one_back)
            return one_back

        n = len(nums)
        if n == 1:
            return nums[0]
        return max(getMax(0, n-1), getMax(1, n))

        


        