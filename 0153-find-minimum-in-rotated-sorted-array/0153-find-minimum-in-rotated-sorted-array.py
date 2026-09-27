class Solution:
    def findMin(self, nums: List[int]) -> int:


        '''
        min element sorted rotated array

        nums[mid] > nums[mid+1]
            return mid+1

        nums[mid-1] > nums[mid]
        return mid

        '''


        n = len(nums)
        if n ==0:
            return -1
        if n ==1:
            return nums[0]

        if nums[0] < nums[n-1]:
            return nums[0]

        left = 0
        right = len(nums)-1

        while left <= right:
            mid = (left+right)//2

            if nums[mid] > nums[mid+1]:
                return nums[mid+1]
            if nums[mid-1] > nums[mid]:
                return nums[mid]
            
            if nums[left] <= nums[mid]:
                left = mid + 1
            else:
                right = mid - 1
        return -1







        # '''
        # min in rotated array

        # left = 0
        # right = len(nums)-1

        # while left < right:
        #     mid = (left+right)//2
        #     if nums[mid] > nums[right]:
        #         left = mid+1
        #     else:
        #         right = mid
        # return left
        # '''

        # # left = 0
        # # right = len(nums)-1

        # # while left < right:
        # #     mid = (left+right)//2
        # #     if nums[mid] > nums[right]:
        # #         left = mid+1
        # #     else:
        # #         right = mid
        # # return nums[left]

        # '''
        # 4,5,6,7,0,1,2
        # 4,5,6,7,0,1,2
        # 0,1,2,3,4,5,6

        # mid = 3

    
        # '''
        # if len(nums) == 1:
        #     return nums[0]

        # left = 0
        # right = len(nums) - 1

        # if nums[right] > nums[0]:
        #     return nums[0]

        # while left <= right:
        #     mid = ((left + right) // 2)

        #     if nums[mid] > nums[mid+1]:
        #         return nums[mid+1]
        #     if nums[mid-1] > nums[mid]:
        #         return nums[mid]
        #     if nums[mid] > nums[0]:
        #         left = mid+1
        #     else:
        #         right = mid-1
        # return nums[left]



        # # left = 0
        # # right = len(nums) - 1

        # # while left <= right:
        # #     mid = (left + right) // 2

        # #     if mid > 0 and nums[mid] < nums[mid - 1]:
        # #         return nums[mid]

        # #     if nums[mid] >= nums[left]:
        # #         left = mid + 1
        # #     else:
        # #         right = mid - 1













        # # left = 0
        # # right = len(nums)-1

        # # while left < right:
        # #     mid = (left+right)//2
        
        # #     if nums[right] < nums[mid]:
        # #         left = mid+1
        # #     else:
        # #         right = mid
        # # return nums[left]
        