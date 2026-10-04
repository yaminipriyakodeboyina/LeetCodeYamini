class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]:


        '''
            1-9 

            number is only once

            sum up to n
            k numbers



        '''

        def backtracking(i):
            nonlocal total
            if len(path) == k:
                if total == n:
                    result.append(path[:])
                    return
                elif total > n:
                    return

            for j in range(i, 10):

                path.append(j)
                total += j
                backtracking(j+1)
                total -= j
                path.pop()



        result = []
        path = []
        total = 0
        backtracking(1)
        return result

        '''
        2^9 * d

        sc : k
        '''


        # '''
        # combinations k numebrs sum to n

        # i-9 
        # only once

        # backtracking(i, curr_sum):

        #     if len(path) == k:
        #          if curr_sum == n:
        #             rreault.append(path[::])
        #         return

        #     backtracking(i+1, curr,sum)

        #     path.append(i)
        #     backtracking(i+1, curr_sum+sum)
        #     path.pop()

        # '''

        # def backtracking(i):

            
        #     if len(path) == k and sum(path) == n:
        #         result.append(path[::])
        #         return

        #     if i == 10:
        #         return

        #     # skip
        #     backtracking(i+1)

        #     # take
        #     path.append(i)
        #     backtracking(i+1)
        #     path.pop()


        #     return



        # path = []
        # result = []
        # backtracking(1)
        # return result






















        
        
        # # def backtrack(nums, target, start):
        # #     if len(nums) ==  k and target == n:
        # #         if nums not in ans:
        # #             ans.append(nums)
        # #         return
        # #     if len(nums) >  k or target > n:
        # #         return
            
        # #     # start = cur_nums[-1] + 1 if cur_nums else 1
        # #     for i in range(start,10):
        # #         if i not in nums and target + i <= n and len(nums) < k:
        # #             nums.append(i)
        # #             backtrack(nums[:], target+i, i+1)
        # #             nums.pop()
                    
        # # ans =[]
        # # backtrack([],0,1)
        # # return ans
                    