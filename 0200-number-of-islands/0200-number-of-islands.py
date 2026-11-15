class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        '''

        1's and 0's

        no of islands

        dfs:
            mark the cell visisted by assigning the value to 0
        iterate overeach cell:
            if 1
                do dfs
                island +=1
        return island

        time complexity O(ROWS*COLS)
        
        space complexity O(ROWS*COLS)

        '''

        def dfs(r,c):

            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == "0":
                return

            grid[r][c] = "0"
            
            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                dfs(nr, nc)



        if not grid or not grid[0]:
            return 0
        rows = len(grid)
        cols = len(grid[0])
        directions = [(1,0), (-1,0),(0,-1),(0,1)]

        islands = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    dfs(r,c)
                    islands += 1
        
        return islands
        