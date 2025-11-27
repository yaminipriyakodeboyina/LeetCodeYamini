class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        
        splits = k
        
        left = max(nums)
        right = sum(nums)
        
        while left < right:
            
            mid = (left +right)//2
            
            subarray_sum=0
            cuts = 0
            for num in nums:
                if subarray_sum+num <= mid:
                    subarray_sum +=num
                else:
                    subarray_sum = num
                    cuts +=1
            if cuts >= k:
                left = mid + 1
            else:
                right = mid
        return left
                