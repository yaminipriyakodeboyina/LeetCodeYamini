class Solution:
    def search(self, nums: List[int], target: int) -> int:


        '''
        left = 0
        right = len(nums)-1

        while left < right:
            mid = (left+right)//2
            if nums[mid] == target:
                return mid
            if nums[left] < nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid - 1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        return -1
         '''


        left = 0
        right = len(nums)-1

        while left <= right:
            mid = (left+right)//2
            if nums[mid] == target:
                return mid
            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        return -1

        # '''
        # binary search

        # left =0
        # right = len(nums)-1

        # while left <= right:
        #     if num[mid] == target:
        #         return mid
        #     if nums[mid] > nums[0]:
        #         if nums[mid] < target:
        #             left = mid+1
        #         else:
        #             right = mid -1
        #     else:
        #         if nums[mid] < target:
        #             left = mid+1
        #         else:
        #             right = mid -1
        # return -1

        # '''











        # # left = 0
        # # right = len(nums) -1

        # # while left <= right:
        # #     mid = (left + right) // 2
            
        # #     if nums[mid] == target:
        # #         return mid
        # #     elif nums[mid] >= nums[left]:
        # #         if nums[left] <= target < nums[mid]:
        # #             right = mid -1
        # #         else:
        # #             left = mid+1
        # #     else:
        # #         if nums[mid] < target <= nums[right]:
        # #             left = mid + 1
        # #         else:
        # #             right = mid - 1 
        # # return -1


        # left = 0
        # right = len(nums)-1

        # while left <= right:
        #     mid = (left+right)//2
        #     if nums[mid] == target:
        #         return mid
        #     if nums[mid] >= nums[left]:
        #         if nums[left] <= target < nums[mid]:
        #             right = mid-1
        #         else:
        #             left = mid + 1
        #     else:
        #         if nums[mid] < target and target <= nums[right]:
        #             left = mid+1
        #         else:
        #             right = mid -1
        # return -1

















        # # # left = 0
        # # # right = len(nums)-1
        # # # last = len(nums) -1

        # # # while left <= right:
        # # #     mid = (left + right)//2
        # # #     if nums[mid] == target:
        # # #         return mid
        # # #     elif nums[mid] >= nums[left]:
        # # #         if nums[mid] > target and target >= nums[left]:
        # # #             right = mid-1
        # # #         else:
        # # #             left = mid+1
        # # #     else:
        # # #         if nums[mid] < target and target <= nums[right]:
        # # #             left = mid+1
        # # #         else:
        # # #             right = mid -1

        # # # return -1


            


            










        
        # # left=0
        # # right=len(nums)-1
        # # while(left<=right):
        # #     mid=(left+right)//2
        # #     if nums[mid]==target:
        # #         return mid
            
        # #     elif nums[mid]<nums[0]:
        # #         if target>nums[mid] and target >=nums[0]:
        # #             right=mid-1
        # #         elif target>nums[mid] and target<nums[0]:
        # #             left=mid+1
        # #         elif target<nums[mid]:
        # #             right=mid-1
        # #     else:
        # #         if nums[mid]<target:
        # #             left=mid+1
        # #         elif nums[mid]>target and nums[0]>target:
        # #             left=mid+1
        # #         elif nums[mid]>target and nums[0]<=target:
        # #             right=mid-1
        # # return -1
            
            
            
            
            
            
        # #     elif nums[mid]>target and nums[0]>target:
        # #         left=mid+1
        # #     elif nums[mid]>=target and nums[0]<=target:
        # #         right=mid
        # #     elif nums[mid]<target and nums[len(nums)-1]<target:
        # #         right=mid-1
        # #     elif nums[mid]<=target and nums[len(nums-1)]>=target:
        # #         left=mid
        # # return -1