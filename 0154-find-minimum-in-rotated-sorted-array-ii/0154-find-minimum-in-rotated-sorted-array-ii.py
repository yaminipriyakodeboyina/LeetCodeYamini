class Solution:
    def findMin(self, nums: List[int]) -> int:

        '''
        1,1,0,1,1,1,1
        0,1,2,3,4,5,6
        '''

        left = 0
        right = len(nums) - 1

        while left < right:
            mid = (left + right) // 2
            if nums[mid] == nums[left] == nums[right]:
                left+=1
                right-=1
            elif nums[mid] > nums[right]:
                left = mid+1
            else:
                right = mid
        return nums[left]
        