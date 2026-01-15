class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n= len(nums)
        rangeSum = (n* (n+1))//2
        numsSum = sum(nums)
        return rangeSum - numsSum
        