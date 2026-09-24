class Solution:
    def findUnsortedSubarray(self, nums: list[int]) -> int:



        '''
        6   3   4   5   2   4   

        2 
        6
        0


        24810
        6

        increasing or equal

        find first lower element than previous

        find last element that is smaller than later

        4526758

        -inf

        4

        '''

        max_seen = float("-inf")
        right = -1
        n = len(nums)

        for i in range(n):
            if nums[i] < max_seen:
                right = i
            max_seen = max(max_seen, nums[i])

        if right == -1:
            return 0
        
        left = 0
        min_seen = float("inf")
        for i in range(n-1, -1, -1):
            if nums[i] > min_seen:
                left = i
            min_seen = min(min_seen, nums[i])
        return right-left+1