class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        
        
        
        def findBound(nums, target, isFirst):
            left = 0
            right = len(nums) - 1
            while left <= right:
                mid = (left + right) // 2
                if nums[mid] == target:
                    if isFirst:
                        if mid == left or nums[mid-1] < target:
                            return mid
                        right = mid -1
                    else:
                        if mid == right or nums[mid+1]> target:
                            return mid
                        left = mid+1
                elif nums[mid] < target:
                    left = mid+1
                else:
                    right = mid-1
            
            return -1
        
        lower = findBound(nums,target, True)
        if lower == -1:
            return [-1,-1]
        higher = findBound(nums,target, False)
        return [lower, higher]
        
