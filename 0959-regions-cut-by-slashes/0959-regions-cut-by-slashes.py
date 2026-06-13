class Solution:


    def regionsBySlashes(self, grid: List[str]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        expanded_rows = 3 * rows
        expanded_cols = 3 * cols

        expanded_grid = [[0] * expanded_cols for _ in range(expanded_rows)]

        for row in range(rows):
            for col in range(cols):
                base_row = row*3
                base_col = col*3
                if grid[row][col] == "/":
                    expanded_grid[base_row][base_col+2] = 1
                    expanded_grid[base_row+1][base_col+1] = 1
                    expanded_grid[base_row+2][base_col] = 1
                elif grid[row][col] == "\\":
                    expanded_grid[base_row][base_col] = 1
                    expanded_grid[base_row+1][base_col+1] = 1
                    expanded_grid[base_row+2][base_col+2] = 1

        def dfs(r,c):

            if not 0 <= r < expanded_rows or not 0 <= c < expanded_cols:
                return
            visited.add((r,c))
            for dr, dc in neighbors:
                nr, nc = r + dr, c + dc
                if (nr,nc) not in visited and expanded_grid[r][c] == 0:
                    dfs(nr,nc)


            
        visited = set()
        regions =0
        neighbors = [(1,0),(0,1),(-1,0),(0,-1)]
        for r in range(expanded_rows):
            for c in range(expanded_cols):
                if (r,c) not in visited and expanded_grid[r][c] == 0:
                    dfs(r,c)
                    regions +=1
        return regions











        
        