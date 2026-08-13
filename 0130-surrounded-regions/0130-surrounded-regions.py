class Solution:
    def solve(self, board: List[List[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        
        '''

        Tc O(n^2)
        '''

        def dfs(r,c):
            board[r][c] = "#"

            for dr, dc in directions:
                nr,nc = r+dr, c+dc

                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == "O":
                    dfs(nr, nc)



        rows = len(board)
        cols = len(board[0])
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        for r in range(rows):
            for c in (0,cols-1):
                if board[r][c] == "O":
                    dfs(r,c)

        for c in range(cols):
            for r in (0,rows-1):
                if board[r][c] == "O":
                    dfs(r,c)


        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "#":
                    board[r][c] = "O"
        


        