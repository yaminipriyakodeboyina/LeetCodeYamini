class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        m = min(nums)
        ma = max(nums)
        l = len(nums)
        n = m+l
        result = []
        for i in range(m,ma+1):
            if i not in nums:
                result.append(i)
        return result