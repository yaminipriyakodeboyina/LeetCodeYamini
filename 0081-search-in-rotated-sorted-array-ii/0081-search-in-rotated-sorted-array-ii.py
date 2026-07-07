class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        
        '''

        target is in nums return True or False
        Brute force
        O(n)

        array sorted and has pivot

        Binary search O(log n)

        1,0,1,1,1
        0,1,2,3,4,5,6,7,8

        left    right       mid
        0       8           4
        0       3           1
       

        left = 0 right length of the nums
        left <= right
        cal mid 
        nums[mid] >= nums[left]
            nums[left] <= target < nums[mid]  # 7 <= 7 <9
                right = mid-1
            else:
                left = mid+1
        else
            nums[mid] < target <= nums[right]:
                left = mid+1
            else:
                right = mid -1

         


        '''
        if len(nums) == 1:
            return nums[0] == target

        left = 0
        right = len(nums)-1
        n = len(nums)
        while left <= right:
            mid = (left+right)//2
            if nums[mid] == target:
                return True
            if nums[left] == nums[mid] == nums[right]:
                left += 1
                right -= 1
            elif nums[mid] >= nums[left]:
                if nums[left] <= target < nums[mid]:
                    right = mid-1
                else:
                    left = mid+1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid+1
                else:
                    right = mid-1
        return False

        