import math
class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        f = 0
        l = len(nums)-1
        k = l
        res = [0]*len(nums)
        while f <= l:
            if nums[f]*nums[f] > nums[l]*nums[l]:
                res[k] = nums[f]*nums[f]
                f+=1
            else:
                res[k] = nums[l]*nums[l]
                l -=1
            k -= 1
        return res