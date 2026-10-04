class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:




        '''
        distinct integers

        target

        unique comb candidates
            - sum to target

        same bunber - > unlimited times

        [1,2,3] taget 2

        [1,1][2]

        bactracking(i):

            if total == target:
                apped to result
            if total > target:
                return

            ietarte over (i, n):
                path.append(nums[i])
                total+=nums[i]
                backtracking(i)
                pop from path
                sub tota;


        path = []
        total= 0
        n = len(nums)
        result=[]
        bactracking(0)
        return result

        '''

        def backtracking(i):
            nonlocal total
            if total == target:
                result.append(path[:])
                return
            elif total > target:
                return

            for j in range(i, n):
                path.append(candidates[j])
                total+=candidates[j]
                backtracking(j)
                path.pop()
                total -= candidates[j]





        path = []
        result = []
        total = 0
        n = len(candidates)
        backtracking(0)
        return result





        # '''
        # def backtracking():
        #     if total == target:
        #         result.append(path)
        #         return
        #     elif total > target:
        #         return

        #     for num in nums:
        #         total += num
        #         path.append(num)
        #         backtracking()
        #         total -= path[-1]
        #         path.pop()
                
        # path = []
        # total = 0
        # result = []
        # bacltracking()
        # return result
        # '''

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



        # # def backtracking(j):
        # #     nonlocal total, path, result
        # #     if total == target:
        # #         result.append(path[:])
        # #         return
        # #     elif total > target:
        # #         return

        # #     for i in range(j,len(candidates)): # 2
        # #         total += candidates[i]
        # #         path.append(candidates[i])
        # #         backtracking(i)
        # #         total -= path[-1]
        # #         path.pop()
                
        # # path = [] # [2,3,6,7]. [2]
        # # total = 0 # 2
        # # result = []
        # # backtracking(0)
        # # return result

        
        