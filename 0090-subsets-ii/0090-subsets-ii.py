class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
       


       

        def backtracking(index):
            result.append(path[:])
            if index >= len(nums):
                return
            for i in range(index, len(nums)):
                if i != index and nums[i] == nums[i-1]:
                    continue
                path.append(nums[i])
                backtracking(i+1)
                path.pop()
            

        nums.sort()
        result = []
        path = []
        backtracking(0)
        return result
        