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
        
        # # '''

        # # farthest = 0

        # # for i in range(len(nums)):
        # #     farthest = max(nums[i], farthest-1)
        # #     if farthest >= len(nums)-1-i:
        # #         return True
        # #     elif farthest <= 0:
        # #         return False
        # lastpos = len(nums)-1
        # for i in range(len(nums)-1, -1, -1):
        #     if i+nums[i] >= lastpos:
        #         lastpos = i
        # return lastpos == 0

        '''
        1.....

        iterate over the nums:
        end = max(max, end)
        if end >= len(nums)


        0   1   2   3
        0   0   0   0

        1   1   1   1

        1   

        end = 0
        while 
        end = max(end, index+nums[index])
        if end > n:
            return true

        nums[1] 
        '''
        # end = 0
        # for i in range(len(nums)):
        #     end = max(end, i+nums[i])
        #     if end >= len(nums):
        #         return True
        # return False

        n = len(nums)
        end = 0
        for i in range(n):
            end  = max(end, nums[i]+ i)
            if end >= n-1:
                return True
            elif end <= i:
                return False
        return False