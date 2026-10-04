class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        '''
        [] [1][2][1,2]

        [], [1], [2], [3], [1,2], [1,2,3], [2,3]

        nums
        path
        backtracking(0)

            if i == n:
                return
            result.append(path[:])

            for i in range(n):
                path.append()
                bactracking(i+1)
                path.pop
        '''
        def backtracking(i):
            
            for j in range(i, n):
                path.append(nums[j])
                result.append(path[:])
                backtracking(j+1)
                path.pop()


        path = []
        result = [[]]
        n = len(nums)
        backtracking(0)
        return result




        '''

        [1,2,3]

        [],[1],[2],[3],[1,2][1,3],[2,3],[1,2,3]


        backtracking
        path = []
        result =m[]
        bactracking(i)
            result.append(path)
            iterate k over the from i:
                path.append(nums[k])
                bactracking(k+1)
            return 
        bactracking(0)

        TC: (2^n)*n
        SC: n (rescursion tree)
            n*2^n + n. < space complexity including result

        [1,1]

        [],[1],[1]

        '''

        # def dp(i):
            
        #     result.append(path.copy())
        #     for k in range(i,n):
        #         if k-1 >=i and nums[k-1] == nums[k]:
        #             continue
        #         path.append(nums[k])
        #         dp(k+1)
        #         path.pop()


        # path= []
        # result = []
        # n = len(nums)
        # dp(0)
        # return result


       

        # # def dp(start):

        # #     result.append(path.copy())
        # #     for i in range(start, n):
        # #         path.append(nums[i])
        # #         dp(i+1)
        # #         path.pop()



        # # n = len(nums)
        # # path = []
        # # result = []
        # # dp(0)
        # # return result


        # '''
        # dp(i):
        # if i == len(num):
        #     return 
        # result.append(path[:])

        # iterate over i, n
        #     path.append(nums[i])
        #     dp(i+1)
        #     path.pop()

        # path
        # dp(0)
        # '''
    