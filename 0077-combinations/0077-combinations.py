class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:

        '''
        1,2,3,4

        [1,2][2,3][3,4] [1,4]

        
        backtracking(i):
            if i == k:
                result.appen(path[:])
                return
            iterate through i to n:
                path.append()
                bactracking(i+1)
                path.pop()

        path = []
        result = []
        bactracking(0)
        retur result

        Tc nck* O(k)
        sc o(k)
        '''


        def backtracking(i):
            if len(path) == k:
                result.append(path[:])
                return

            for j in range(i,n+1):
                path.append(j)
                backtracking(j+1)
                path.pop()



        path = []
        result = []
        backtracking(1)
        return result

















        # '''
        # n = 3
        # k = 2
        # [1,2,3]

        # [1,2][2,3][1,3]

        # ---
        # '''

        # def backtracking(i):
        #     if len(path) == k:
        #         result.append(path.copy())
        #         return

        #     for j in range(i, n+1):
        #         path.append(j)
        #         backtracking(j+1)
        #         path.pop()
        #     return


        # result = []
        # path=[]
        # backtracking(1)
        # return result



        