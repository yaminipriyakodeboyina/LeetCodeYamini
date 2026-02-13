class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        result = set()
        seq = []

        def getSubsets(subset, i):
            result.add(tuple(subset))
            if i>=len(nums):
                return

            for j in range(i, len(nums)):
                seq.append(nums[j])
                getSubsets(seq, j+1)
                seq.pop()
        nums.sort()
        getSubsets([], 0)
        return list(result)
            
        