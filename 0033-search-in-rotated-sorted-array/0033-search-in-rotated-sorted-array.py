class Solution:
    def search(self, nums: List[int], target: int) -> int:


        '''
        ARRAY IS LEFT ROTATED
        target

        binary search

        left = 0 right = len(nums)-1

        mid

        while left <= right:

            if nums[mid] == target:
                return mid

                elif nums[o] <= nums[mid]  :
                    if nums[target] < nums[mid]:
                        right = mid-1
                    else:
                        left = mid+1
                else:
                    if target < nums[mid]:
                        right = mid -1
                    else:
                        left = mid+1
        '''


        # left = 0

        # right = len(nums)-1

        # mid = (left+right)//2

        # while left <= right:
        #     mid = (left+right)//2

        #     if nums[mid] == target:
        #         return mid
        #     elif nums[left] <= nums[mid]:
        #         if nums[left] <= target < nums[mid]:
        #             right = mid - 1
        #         else:
        #             left = mid + 1
        #     else:
        #         if nums[mid] < target <= nums[right]:
        #             left = mid + 1
        #         else:
        #             right = mid - 1
        # return -1



        left = 0

        right = len(nums)-1


        while left <= right:

            mid = (left+right)//2

            if nums[mid] == target:
                return mid

            elif nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid-1
                else:
                    left = mid+1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid+1
                else:
                    right = mid-1
        return -1














        # '''
        # 12345
        # 345612

        # 3 4 5 6 1 2

        # mid = (left+right)//2
        # if nums[mid] == target:
        #     return mid
        # if nums[mid] > nums[left]:
        #     if nums[left] >= target > num[mid]:
        #         right = mid - 1
        #     else:
        #         left = mid + 1
        # else:
        #     if nums[mid] < target  <= nums[right]:
        #         left = mid + 1
        #     else:
        #         right = mid - 1

        # '''

        # '''
        # left = 0
        # right = len(nums)-1

        # while left <= right:
        #     mid = (left+right)//2

        #     if nums[mid] > nums[left]
        # '''


        # left = 0
        # right = len(nums)-1
        # n = len(nums)
        # while left <= right:
        #     mid = (left+right)//2
        #     if nums[mid] == target:
        #         return mid
        #     if nums[mid] >= nums[left]:
        #         if nums[left] <= target < nums[mid]:
        #             right = mid-1
        #         else:
        #             left = mid+1
        #     else:
        #         if nums[mid] < target <= nums[right]:
        #             left = mid+1
        #         else:
        #             right = mid-1
        # return -1




        
        # # left = 0 # [4,5,6,7,0,1,2] # 0
        # # right = len(nums)-1 # 2

        # # while left <= right:
        # #     mid = (left + right)//2 # 1

        # #     if nums[mid] == target: # 3 == 1
        # #         return mid
        # #     if nums[mid] >= nums[left]: # 3 > 1
        # #         if nums[left] <= target < nums[mid]: # 4  >= 0 > 7
        # #             right = mid - 1
        # #         else:
        # #             left = mid + 1 # 4
        # #     else:
        # #         if nums[mid] < target  <= nums[right]: # 3 < 1 < 5
        # #             left = mid + 1 #
        # #         else:
        # #             right = mid - 1 # 0
        # # return -1