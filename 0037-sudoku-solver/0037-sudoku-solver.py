class Solution:
    def solveSudoku(self, board: List[List[str]]) -> None:

        '''

        row, col, box 1-9
        row = [[]*m]
        column = [[]*3]*3

        00  01  02 <- 0,1,2. = row//3 =0       col//3
        10  11  12 <- 3,4,5  = row//3 = 1
        20  21  22
        box = row // 3,  

        backtracking(i,j). - row grid[i:]
        if i == m:
            save matrix
            return 
        if j == n:
            dp(r+1,0)
        
            fotr i in [1-9]
            row, colum, box
            matrix[i][j]
            dp(i,j+1)

            row
            colum
            box
        return

        TC O(9*8*7...1)
        TC n!*n
        SC o(n^2)
        '''

        def backtracking(i,j):
            if i == m:
                return True
            if j == n:
                return backtracking(i+1,0)
            if board[i][j] == ".":
                for num in range(1,10):
                    num_str = str(num)
                    if num_str not in row[i] and num_str not in col[j] and num_str not in box[i//3][j//3]:
                        row[i].add(num_str)
                        col[j].add(num_str)
                        box[i//3][j//3].add(num_str)
                        board[i][j] = num_str
                        if backtracking(i,j+1):
                            return True
                        board[i][j] = "."
                        row[i].remove(num_str)
                        col[j].remove(num_str)
                        box[i//3][j//3].remove(num_str)
            else:
                return backtracking(i,j+1)
            return False





        result = None
        m = len(board)
        n = len(board[0])

        row = [set() for _ in range(m)]
        col = [set() for _ in range(m)]
        box = [[set() for _ in range(3)] for _ in range(3)]
        for i in range(m):
            for j in range(n):
                if board[i][j] != ".":
                    row[i].add(board[i][j])
                    col[j].add(board[i][j])
                    box[i//3][j//3].add(board[i][j])
        backtracking(0,0)



        





















        # """
        # Do not return anything, modify board in-place instead.

        # backtracking
        # rowset[i]
        # colset[i]
        # boxset[i][j] = n/n = sqrt(n)/sqrt(n)
        # for i in range (row):
        #     for j in range(col)
        #         add to the matrix 
        #         baactrack
        #         remove the added elemnt

        # """

          

        # def backtracking(pos):
        #     nonlocal board, row_set,col_set, box_set, result
        #     row = pos//n
        #     col = pos % n
        #     if pos == n*n:
        #         result = board
        #         return True
            
        #     for k in range(1,n+1):
        #         if board[row][col] == ".":
        #             char = str(k)
        #             if (
        #                 char not in row_set[row]
        #                 and char not in col_set[col]
        #                 and char not in box_set[row//box][col//box]
        #             ):
        #                 board[row][col] = char
        #                 row_set[row].add(char)
        #                 col_set[col].add(char)
        #                 box_set[row//box][col//box].add(char)
        #                 if backtracking(pos+1):
        #                     return True
        #                 row_set[row].remove(char)
        #                 col_set[col].remove(char)
        #                 box_set[row//box][col//box].remove(char)
        #                 board[row][col] = "."
        #         else:
        #             return backtracking(pos+1)
        #     return False


        # n= len(board)
        # box = int(sqrt(n))
        # row_set = [set() for _ in range(n)]
        # col_set = [set() for _ in range(n)]
        # box_set = [[set() for _ in range(box)] for _ in range(box)] 
        # result = None
        # for i in range(n):
        #     for j in range(n):
        #         if board[i][j] != ".":
        #             row_set[i].add(board[i][j])
        #             col_set[j].add(board[i][j])
        #             box_set[i//box][j//box].add(board[i][j])

        
        # backtracking(0)
        # return result

        