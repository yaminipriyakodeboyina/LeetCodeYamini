class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        

        '''
        no of islands
        1, 0 connected horizontally and vertically

        bfs or dfs


        iterate through all the cells
            if the cell  == 1:
                dfs(cell)
                count += 1
        return count


        time complexity O(rows*cols)
        space complexity  Or(ows *cols)

        cell as 0 <- visited

        '''


        def dfs(r,c):
            if not (0 <= r < rows and  0 <= c < cols) or grid[r][c] == "0":
                return 
            
            grid[r][c] = "0"
            for dr, dc in directions:
                dfs(r+dr, c+dc)
            return


        if not grid or not grid[0]:
            return 
        rows = len(grid)
        cols = len(grid[0])
        count = 0
        directions = [(1,0), (-1,0), (0,1),(0,-1)]

        for r in range(rows):
            for c in range(cols):

                if grid[r][c] == "1":
                    dfs(r,c)
                    count += 1
        return count




