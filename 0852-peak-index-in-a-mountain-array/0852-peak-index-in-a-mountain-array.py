class Solution:
    def peakIndexInMountainArray(self, arr: List[int]) -> int:
        # nums = arr
        # left = 0
        # right = len(nums)-1

        # while left < right:
        #     mid = (left+right)//2

        #     if nums[mid] < nums[mid+1]:
        #         left = mid+1
        #     else:
        #         right = mid
        # return left


        # nums = arr
        # left = 0
        # right = len(nums)-1

        # while left < right:
        #     mid = (left+right)//2
            
        #     if nums[mid] < nums[mid+1]:
        #         left = mid+1
        #     else:
        #         right = mid
        # return left

        nums = arr
        left = 0

        right = len(nums)-1

        while left < right:

            mid = (left+right)//2

            if nums[mid] > nums[mid+1]:
                right = mid
            else:
                left = mid+1
        return left

        