class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        sortedNums = sorted(nums)
        minDiff = float("inf")
        if len(nums) ==1:
            return 0
        for i in range(len(nums)-k+1):
            diff = sortedNums[i+k-1]-sortedNums[i]
            if  minDiff > diff:
                minDiff = diff
        return minDiff


        