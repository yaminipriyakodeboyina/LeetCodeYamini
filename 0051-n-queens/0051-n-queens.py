class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:

       
       

        '''
        Bactracking and recursion

        

        result = []
        path = []
        bactracking(0)
        row, col, diagnoal and anidiagnot set
        if r == n:
            add to the result path
        for in that column
                place the queen in path
                backtracking(1)
                remove queen  in path
            return that result
        '''
        def backtracking(row):
            if row == n:
                result_matrix = []
                for matrix_row in matrix:
                    result_row = "".join(matrix_row)
                    result_matrix.append(result_row)
                result.append(result_matrix)
                return

            for col in range(n):
                if col not in cols_used and row+col not in anti_diagnol and row - col not in diagnol :
                    matrix[row][col] = "Q"
                    cols_used.add(col)
                    diagnol.add(row-col)
                    anti_diagnol.add(row+col)
                    backtracking(row+1)
                    matrix[row][col] = "."
                    cols_used.remove(col)
                    diagnol.remove(row-col)
                    anti_diagnol.remove(row+col)




        result = []
        matrix = [["."] * n for _ in range(n) ]
        cols_used = set()
        diagnol = set()
        anti_diagnol = set()
        backtracking(0)
        return result
        