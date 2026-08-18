class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:

        '''
        def backtracking():
            if total == target:
                result.append(path)
                return
            elif total > target:
                return

            for num in nums:
                total += num
                path.append(num)
                backtracking()
                total -= path[-1]
                path.pop()
                
        path = []
        total = 0
        result = []
        bacltracking()
        return result
        '''

        def backtracking(j):
            nonlocal total, path, result
            if total == target:
                result.append(path[:])
                return
            elif total > target:
                return

            for i in range(j,len(candidates)): # 2
                total += candidates[i]
                path.append(candidates[i])
                backtracking(i)
                total -= path[-1]
                path.pop()
                
        path = [] # [2,3,6,7]. [2]
        total = 0 # 2
        result = []
        backtracking(0)
        return result



        # def backtracking(j):
        #     nonlocal total, path, result
        #     if total == target:
        #         result.append(path[:])
        #         return
        #     elif total > target:
        #         return

        #     for i in range(j,len(candidates)): # 2
        #         total += candidates[i]
        #         path.append(candidates[i])
        #         backtracking(i)
        #         total -= path[-1]
        #         path.pop()
                
        # path = [] # [2,3,6,7]. [2]
        # total = 0 # 2
        # result = []
        # backtracking(0)
        # return result

        
        