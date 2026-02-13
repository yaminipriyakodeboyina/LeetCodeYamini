class Solution:
    def findSubsequences(self, nums: List[int]) -> List[List[int]]:
        result = set()

        def getPossibilities(path, i):
            if len(path) > 1:
                result.add(tuple(path))
            if i >= len(nums):
                return
            
            for j in range(i+1, len(nums)):
                if i==-1 or nums[j] >= nums[i]:
                    getPossibilities(path+[nums[j]], j)

        getPossibilities([],-1)
        return list(result)
                
            
            


        