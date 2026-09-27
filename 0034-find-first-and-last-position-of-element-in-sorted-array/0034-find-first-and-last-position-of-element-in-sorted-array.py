class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:



        '''
        first and last position



        '''
        def first():
            left = 0

            right = len(nums)-1

            while left < right:

                mid = (left+right)//2

                if nums[mid] >= target:
                    right = mid
                else:
                    left = mid + 1
            return left if nums[left] == target else -1

        
        def last():

            left = 0
            right = len(nums)-1

            while left < right:
                
                mid = ((left+right)//2) + 1

                if nums[mid] <= target:
                    left = mid
                else:
                    right = mid - 1
            return right if nums[right] == target else -1

        if not nums:
            return [-1,-1]
        return [first(), last()]
        



















        # # first and last
        # # Brute TC O(n) SC O(1)
        # # TC(logn) SCO(1)
        # # while l <= right
        # #mid < target
        # # left = mid +1
        # # mid > target
        # # right = mid
        # # mid = target
        # # right = mid
        # # return 
        # def findLowestBound():
        #     left = 0
        #     right = len(nums)-1
        #     while left < right:
        #         mid = (left+right)//2
        #         if nums[mid] >= target:
        #             right =  mid
        #         else:
        #             left = mid + 1
        #     return  left if nums and nums[left] == target else -1

        # def findUpperBound():
        #     left = 0
        #     right = len(nums)-1
        #     while left < right:
        #         mid = ((left+right)//2) + 1
        #         if nums[mid] <= target:
        #             left = mid
        #         else:
        #             right = mid -1
        #     return right if nums and nums[right] == target else -1

        # lowest = findLowestBound()
        # upper = findUpperBound()
        # return [lowest, upper]


        # '''

        # '''
        # left = 0
        # right =n-1

        

        
        
        
        # # def findBound(nums, target, isFirst):
        # #     left = 0
        # #     right = len(nums) - 1
        # #     while left <= right:
        # #         mid = (left + right) // 2
        # #         if nums[mid] == target:
        # #             if isFirst:
        # #                 if mid == left or nums[mid-1] < target:
        # #                     return mid
        # #                 right = mid -1
        # #             else:
        # #                 if mid == right or nums[mid+1]> target:
        # #                     return mid
        # #                 left = mid+1
        # #         elif nums[mid] < target:
        # #             left = mid+1
        # #         else:
        # #             right = mid-1
            
        # #     return -1
        
        # # lower = findBound(nums,target, True)
        # # if lower == -1:
        # #     return [-1,-1]
        # # higher = findBound(nums,target, False)
        # # return [lower, higher]
        
