class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:


        '''
        n queens
        n rows
        n cols

        col = set()
        backtracking(i). solution for matrx[1:][::]

        if i == m:
            save board into result
        ietarte throught colms
            if there is no queen
                add the queen in board
                add to col
                backtracking(i+1)
                remove the queen
                renove from column

        return result

        n*n-1*n-2*1
        TC n!
        sc o(n*2)
        '''

        def backtracking(i):
            
            if i == n:
                result.append(["".join(row[:]) for row in chess])
                return

            
            for j in range(n):
                if j not in col and i+j not in diagnol and i-j not in anti_diagnol:
                    col.add(j)
                    diagnol.add(i+j)
                    anti_diagnol.add(i-j)
                    chess[i][j] = "Q"
                    backtracking(i+1)
                    col.remove(j)
                    diagnol.remove(i+j)
                    anti_diagnol.remove(i-j)
                    chess[i][j] = "."
            return 



        result = []
        chess = [["."]*n for _ in range(n)]
        col = set()
        diagnol = set()
        anti_diagnol  = set()
        backtracking(0)
        return result


        '''
        .Q
        ..

        row     column      col   diagnol       antidiagnol  result
        0       0           0       0               0                   dp(0)
        1       0                                                       dp(1)
        1       1           1       2               

            dp(0)   
        '''





       
       

        # '''
        # Bactracking and recursion

        

        # result = []
        # path = []
        # bactracking(0)
        # row, col, diagnoal and anidiagnot set
        # if r == n:
        #     add to the result path
        # for in that column
        #         place the queen in path
        #         backtracking(1)
        #         remove queen  in path
        #     return that result
        # '''
        # def backtracking(row):
        #     if row == n:
        #         result_matrix = []
        #         for matrix_row in matrix:
        #             result_row = "".join(matrix_row)
        #             result_matrix.append(result_row)
        #         result.append(result_matrix)
        #         return

        #     for col in range(n):
        #         if col not in cols_used and row+col not in anti_diagnol and row - col not in diagnol :
        #             matrix[row][col] = "Q"
        #             cols_used.add(col)
        #             diagnol.add(row-col)
        #             anti_diagnol.add(row+col)
        #             backtracking(row+1)
        #             matrix[row][col] = "."
        #             cols_used.remove(col)
        #             diagnol.remove(row-col)
        #             anti_diagnol.remove(row+col)




        # result = []
        # matrix = [["."] * n for _ in range(n) ]
        # cols_used = set()
        # diagnol = set()
        # anti_diagnol = set()
        # backtracking(0)
        # return result
        