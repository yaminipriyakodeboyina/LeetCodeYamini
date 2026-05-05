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

        left = 0
        right = len(nums)-1

        while left < right:
            mid = (left+right)//2
            if nums[mid] > nums[right]:
                left = mid+1
            else:
                right = mid
        return nums[left]














        # left = 0
        # right = len(nums)-1

        # while left < right:
        #     mid = (left+right)//2
        
        #     if nums[right] < nums[mid]:
        #         left = mid+1
        #     else:
        #         right = mid
        # return nums[left]
        