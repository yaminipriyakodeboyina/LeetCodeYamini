class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        m = 0
        s = 0
        for i in range(len(nums)):
            if nums[i] == 0:
                m = max(m,s)
                s = 0
            else:
                s += 1
        return max(m,s)

        