class Solution:
    def findMin(self, nums: List[int]) -> int:


        left = 0 
        right = len(nums) -1

        while left < right:

            mid = (left+right)//2
            if nums[left] == nums[mid] == nums[right]:
                left += 1
                right -= 1
            elif nums[mid] > nums[right]:
                left = mid+1
            else:
                right = mid
        return nums[left]
        

        # n = len(nums)
        # if n ==0:
        #     return -1
        # if n ==1:
        #     return nums[0]

        # if nums[0] < nums[n-1]:
        #     return nums[0]

        # left = 0
        # right = len(nums)-1

        # while left <= right:
        #     mid = (left+right)//2

        #     if nums[mid] > nums[mid+1]:
        #         return nums[mid+1]
        #     if nums[mid-1] > nums[mid]:
        #         return nums[mid]
        #     if nums[left] == nums[mid] == nums[right]:
        #         left+=1
        #         right-=1
            
        #     elif nums[0] <= nums[mid]:
        #         left = mid + 1
        #     else:
        #         right = mid - 1
        # return -1
        # # '''
        # # 1,1,0,1,1,1,1
        # # 0,1,2,3,4,5,6
        # # '''

        # # left = 0
        # # right = len(nums) - 1

        # # while left < right:
        # #     mid = (left + right) // 2
        # #     if nums[mid] == nums[left] == nums[right]:
        # #         left+=1
        # #         right-=1
        # #     elif nums[mid] > nums[right]:
        # #         left = mid+1
        # #     else:
        # #         right = mid
        # # return nums[left]
        