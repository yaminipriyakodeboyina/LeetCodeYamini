class Solution:
    def solveSudoku(self, board: List[List[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.

        backtracking
        rowset[i]
        colset[i]
        boxset[i][j] = n/n = sqrt(n)/sqrt(n)
        for i in range (row):
            for j in range(col)
                add to the matrix 
                baactrack
                remove the added elemnt

        """

          

        def backtracking(pos):
            nonlocal board, row_set,col_set, box_set, result
            row = pos//n
            col = pos % n
            if pos == n*n:
                result = board
                return True
            
            for k in range(1,n+1):
                if board[row][col] == ".":
                    char = str(k)
                    if (
                        char not in row_set[row]
                        and char not in col_set[col]
                        and char not in box_set[row//box][col//box]
                    ):
                        board[row][col] = char
                        row_set[row].add(char)
                        col_set[col].add(char)
                        box_set[row//box][col//box].add(char)
                        if backtracking(pos+1):
                            return True
                        row_set[row].remove(char)
                        col_set[col].remove(char)
                        box_set[row//box][col//box].remove(char)
                        board[row][col] = "."
                else:
                    return backtracking(pos+1)
            return False


        n= len(board)
        box = int(sqrt(n))
        row_set = [set() for _ in range(n)]
        col_set = [set() for _ in range(n)]
        box_set = [[set() for _ in range(box)] for _ in range(box)] 
        result = None
        for i in range(n):
            for j in range(n):
                if board[i][j] != ".":
                    row_set[i].add(board[i][j])
                    col_set[j].add(board[i][j])
                    box_set[i//box][j//box].add(board[i][j])

        
        backtracking(0)
        return result

        