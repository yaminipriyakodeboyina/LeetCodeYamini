class Solution:
    def findPeakElement(self, nums: List[int]) -> int:

        '''
        binary search tree
        lowest bound
        '''
        left = 0
        right = len(nums)-1

        while left < right:
            mid = (left+right)//2

            if nums[mid] < nums[mid+1]:
                left = mid+1
            else:
                right = mid
        return left


        # left = 0
        # right = len(nums)-1

        # while left <= right:

        #     if nums[mid+1] > nums[mid]:
                




        # '''
        # binary search

        # left = 0

        # right = len(nums)-1

        # while left < right:
        #     mid = (left + right)//2

        #     if nums[mid] < nums[mid+1]:
        #         left = mid+1
        #     else:
        #         right = mid

        # return left

        # '''

        # left = 0

        # right = len(nums)-1

        # while left < right:
        #     mid = (left + right)//2

        #     if nums[mid] < nums[mid+1]:
        #         left = mid+1
        #     else:
        #         right = mid

        # return left


        # # l =0
        # # r = len(nums)-1
        # # while l<r:
        # #     mid = (l+r) //2
            
        # #     if nums[mid] > nums[mid+1]:
        # #         r = mid
        # #     else:
        # #         l= mid+1
        # # return l



        