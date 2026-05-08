class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        '''

        def bacctracking():
            if len(path) == len(nums):
                result.append(list(path))
            for i in range(len(nums)):
                if nums[i] not in path:
                    path.add(nums[i])
                    bactracking()
                    path.pop()
                    

        return result
        bacctracking()
        path = {}

        '''
        def backtracking():
            if len(path) == len(nums): # 
                result.append(path[:])
                return

            for num in nums: # 
                if num not in used:
                    path.append(num)
                    used.add(num) 
                    backtracking()
                    path.pop()
                    used.remove(num)

        path = [] # [1,2,3], [2,1,3] [2,3,1][1,3,2]
        used = set()
        result = []
        backtracking()
        return list(result)
