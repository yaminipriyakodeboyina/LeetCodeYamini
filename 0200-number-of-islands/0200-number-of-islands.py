class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        '''

        iterate over the each cell and 
        if it not visisted, do dfs
        
        dfs
            mark it as visistde , 2
            iterate over the neighbours and it is land and not visited
            dfs(cell)
        '''
        directions = [(1,0),(0,1),(-1,0),(0,-1)]
        rows = len(grid)
        cols = len(grid[0])
        def dfs(r,c):

            grid[r][c] = "2"

            for dr, dc in directions:

                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                    dfs(nr, nc)

        result = 0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == "1":
                    dfs(i,j)
                    result += 1

        return result





       
       