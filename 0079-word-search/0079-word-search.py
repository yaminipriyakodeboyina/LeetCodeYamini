class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:


        '''
        math the elent and go deeper and return true if len(word) is reached
        visited to avoid explring already explored
        @cache
        backtracking(r,c, i):
            if i == n:
                return True

            if baord[i][j] != word[i]:
                return False
            letter = board[i][j]
            board[i][j]=="*"
            result = False
            for nri
                result = bactracking[nr][nc]:
                if result:
                    break

            bard[i][j] = letter
            return result



        iterate over the rows:
            iterate over the cols
                visited= set()
                bactracking(r,c)

            tc o(n*m*k)
            sc(k)
        '''

        def backtracking(r,c,i):

            if word[i] != board[r][c]:
                return False
            
            if i == len(word)-1:
                return True
            
            letter = board[r][c]
            board[r][c] = "#"
            result = False
            for dr, dc in directions:
                nr = r+dr
                nc = c+dc

                if 0 <= nr < rows and 0 <= nc <cols and board[nr][nc] != "#":
                    result = backtracking(nr,nc,i+1)
                    if result:
                        break

            board[r][c]=letter
            return result
            

                


        rows = len(board)
        cols = len(board[0])
        directions = [(0,1),(1,0),(0,-1),(-1,0)]

        for r in range(rows):
            for c in range(cols):
                if backtracking(r,c,0):
                    return True
        return False





        