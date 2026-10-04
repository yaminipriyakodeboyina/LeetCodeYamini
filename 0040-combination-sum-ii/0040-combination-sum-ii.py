class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:




        def backtracking(i):
            nonlocal total
            if total == target:
                result.append(path[:])
                return
            elif total > target:
                return

            for j in range(i, n):
                if j > i and candidates[j-1] == candidates[j]:
                    continue
                path.append(candidates[j])
                total+=candidates[j]
                backtracking(j+1)
                path.pop()
                total -= candidates[j]





        path = []
        result = []
        total = 0
        n = len(candidates)
        candidates.sort()
        backtracking(0)
        return result


        # def backtracking(j):
        #     nonlocal total
        #     if total == target:
        #         result.append(path[:])
        #         return
        #     elif total > target:
        #         return

        #     for i in range(j,len(candidates)): # 2
        #         if i-1 >= j and candidates[i-1] == candidates[i]:
        #             continue
        #         total += candidates[i]
        #         path.append(candidates[i])
        #         backtracking(i+1)
        #         total -= path[-1]
        #         path.pop()
                
        # path = [] # [2,3,6,7]. [2]
        # total = 0 # 2
        # result = []
        # candidates.sort()
        # backtracking(0)
        # return result
        