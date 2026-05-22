class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:

        '''
        perimeter
        we need to calculate the cells that are adjacent to water

        bfs or dfs
        water - 0
        land - 1
        seen - 2

        rows = len(grid)
        cols = len(grid[0])
        directions = [[0,1],[1,0],[-1,0],[0,-1]]
        perimeter = 0
        def dfs(r,c):

            for dx, dy in directions:
                nr, nc = r+dx, c+dy
                if 0 > nr or nr > rows or 0 > nc or nc > cols or grid[nr][nc] == 0:
                    perimeter += 1
                    continue
                if grid[nr][nc] == 1
                    grid[nr][nc] = 2
                    dfs(nr,nc)

        
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    grid[i][j] = 2
                    dfs(i,j)
        return perimeter

        '''
        

        def dfs(r,c):
            nonlocal perimeter, grid
            for dx, dy in directions:
                nr, nc = r+dx, c+dy
                if 0 > nr or nr > rows-1 or 0 > nc or nc > cols-1 or grid[nr][nc] == 0:
                    perimeter += 1
                    continue
                if grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    dfs(nr,nc)

        rows = len(grid)
        cols = len(grid[0])
        directions = [[0,1],[1,0],[-1,0],[0,-1]]
        perimeter = 0

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    grid[i][j] = 2
                    dfs(i,j)
        return perimeter

        #TC O(N) SC(N)
