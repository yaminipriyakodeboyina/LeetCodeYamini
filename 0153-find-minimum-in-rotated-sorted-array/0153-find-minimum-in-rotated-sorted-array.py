class Solution:
    def findMin(self, nums: List[int]) -> int:
        '''
        min in rotated array

        left = 0
        right = len(nums)-1

        while left < right:
            mid = (left+right)//2
            if nums[mid] > nums[right]:
                left = mid+1
            else:
                right = mid
        return left
        '''

        # left = 0
        # right = len(nums)-1

        # while left < right:
        #     mid = (left+right)//2
        #     if nums[mid] > nums[right]:
        #         left = mid+1
        #     else:
        #         right = mid
        # return nums[left]

        '''
        4,5,6,7,0,1,2
        4,5,6,7,0,1,2
        0,1,2,3,4,5,6

        mid = 3

    
        '''


        left = 0
        right = len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[mid] > nums[right]:
                left = mid+1
            else:
                right = mid
        return nums[left]



        # left = 0
        # right = len(nums) - 1

        # while left <= right:
        #     mid = (left + right) // 2

        #     if mid > 0 and nums[mid] < nums[mid - 1]:
        #         return nums[mid]

        #     if nums[mid] >= nums[left]:
        #         left = mid + 1
        #     else:
        #         right = mid - 1













        # left = 0
        # right = len(nums)-1

        # while left < right:
        #     mid = (left+right)//2
        
        #     if nums[right] < nums[mid]:
        #         left = mid+1
        #     else:
        #         right = mid
        # return nums[left]
        