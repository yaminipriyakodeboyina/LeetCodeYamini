class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        '''
        0,1,2,3,4,5
        3,1,4,5,-1,3

        tc O(n) Sc (1)

        iterate i thru 1,len(nums)+1
            if i not in nums: <- set
                return n
        return len(nums)+2
        return 

        tc O(1)

        care about +ve intergers

        ispresent_1
        3,-1,4,-5,-1,-3
        0,1,2,3,4,5

        1   -1   3   4   5  3
        0   1   2   3   4   5

        is_present          
        True

        -6   -1  -2   -4  -5  -3 
        0   1   2   3   4   5

        '''
        if len(nums) == 0:
            return 1
        
        # seen with sign
        ispresent_1 = False
        for i in range(len(nums)):
            if 0 >= nums[i] or nums[i] > len(nums):
                nums[i] = 1
            elif nums[i] == 1:
                ispresent_1 = True
        
        if not ispresent_1:
            return 1

        for i in range(len(nums)):
            value = abs(nums[i])
            if value == len(nums):
                nums[0] = -abs(nums[0])
            else:
                nums[value] = -abs(nums[value])

        for i in range(1,len(nums)):
            if nums[i] > 0 :
                return i

        if nums[0] > 0:
            return len(nums)

        return len(nums)+1


        

