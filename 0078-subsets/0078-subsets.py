class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        '''
        []
        
        def backtracking(i, path):
            result.append(path)
            if len(path) == len(nums):
                return
            for j in range(i+1, len(nums)):
                backtracking(j, path+nums[j])
        backtracking(-1,[])
        return result

        '''

        def backtracking(i):
            result.append(path[:])
            if i >= len(nums):
                return

            for i in range(i, len(nums)):
                path.append(nums[i])
                backtracking(i+1)
                path.pop()
            
        result = [] 
        path = []
        backtracking(0)
        return result

        #






        # def backtracking(i): #  [], [1][2] [3][1,2], [1,3][1,2,3][2,3][]
        #     result.append(path[:]) # [[],

        #     for j in range(i+1, l): # 0, 
        #         path.append(nums[j])
        #         backtracking(j) # # [1] 
        #         path.pop()

        # path = []
        # result = [] # []
        # l = len(nums)

        # backtracking(-1) # -1,[]
        # return result

        # # 






        
        # # def getSubsets(parent, index):
        # #     if len(parent) == len(nums) or index >= len(nums):
        # #         return
        # #     for i in range(index, len(nums)):
        # #         newSubset = parent + [nums[i]]
        # #         result.append(newSubset)
        # #         getSubsets(newSubset, i+1)

        # # result = [[]]     
        # # getSubsets([], 0)
        # # return result

        