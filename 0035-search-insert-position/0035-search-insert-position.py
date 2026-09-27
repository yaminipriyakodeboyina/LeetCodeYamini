class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:


        left = 0
        right = len(nums)-1

        while left <= right:

            mid = (left+right) // 2

            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                right = mid - 1
            else:
                left = mid + 1
        return left






        # left = 0
        # right = len(nums)-1
        # while left <= right:
        #     mid = (left + right) // 2
        #     if nums[mid] < target:
        #         left = mid + 1
        #     elif nums[mid] > target:
        #         right = mid -1
        #     else:
        #         return mid
        # return left

        # # left, right= 0, len(nums)
        # # while left <= right:
        # #     mid= (left+ right)// 2+1
        # #     # If the midpoint value is greater than or equal to the target,
        # #     # the lower bound is either at the midpoint, or to its left.
        # #     if nums[mid] >= target:
        # #         right = mid
        # #     # The midpoint value is less than the target, indicating the
        # #     # lower bound is somewhere to the right.
        # #     else :
        # #         left= mid+ 1
        # # return left


        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        # # # left = 0 
        # # # right = len(nums) - 1
        # # # while(left <= right):
        # # #     mid = (left+right) // 2
        # # #     if nums[mid] == target:
        # # #         return mid
        # # #     elif nums[mid] < target:
        # # #         left = mid + 1
        # # #     else:
        # # #         right = mid - 1
        # # # return left
