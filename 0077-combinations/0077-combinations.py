class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:

        '''
        n = 3
        k = 2
        [1,2,3]

        [1,2][2,3][1,3]

        ---
        '''

        def backtracking(i):
            if len(path) == k:
                result.append(path.copy())
                return

            for j in range(i, n+1):
                path.append(j)
                backtracking(j+1)
                path.pop()
            return


        result = []
        path=[]
        backtracking(1)
        return result



        