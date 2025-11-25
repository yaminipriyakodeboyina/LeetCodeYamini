class Solution:
    def smallestDivisor(self, nums: List[int], threshold: int) -> int:
        
        def check(divisor):
            val = 0
            for num in nums:
                val += ceil((1.0 * num) / divisor)
            return val <= threshold
        
        right = max(nums)
        left = 1
        ans = -1
        while left <= right:
            mid = (left +right)//2
            
            if check(mid):
                ans = mid
                right = mid - 1
            else:
                left = mid + 1
        return ans
            