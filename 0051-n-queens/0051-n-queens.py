class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:

        '''
        board = ... n*n


        dp(i) placemnets on Q in ith row
        Added_col
        dp(i):

        if i == n:
            add the board to result
        
        for col in range(cols): ----------O(n)
            add Q in the i,col
            add col in Added_col
            dp(i+1)
            remove col from Added_col
            remove Q from the board i col
        result = []
        dp(0) ----------> O(n)
        return result
        time complexity O(n^2)
        space complexity O(n)< for added cols
            O(n) < recursion stack
            = O(n)
        '''



        def dp(i):

            if i == n:
                result.append(["".join(row) for row in board])
                return
            
            for col in range(n):
                if col in visited_col or i+col in anti_diagonal or i-col in diagonal:
                    continue
                visited_col.add(col)
                anti_diagonal.add(i+col)
                diagonal.add(i-col)
                board[i][col] = "Q"
                dp(i+1)
                visited_col.remove(col)
                anti_diagonal.remove(i+col)
                diagonal.remove(i-col)
                board[i][col] = "."
            return
            

        board = [["." for _ in range(n)] for _ in range(n)]
        visited_col = set()
        diagonal = set()
        anti_diagonal = set()
        result = []
        dp(0)
        return result

        '''
        00  01  02
        10  11  12
        20  21  22

        Time complexity O(n!) = N!+s(N)*N^2= N!
        space compelxity O(n^2)
        '''
        