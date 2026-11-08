class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:


        '''
        return no of islands

        iterate over the matrix
            if 1
                dfs
                    visited = 0
                count+=1
        return count

        def getIslandCount(matrix: List[List[str]]) -> int
        '''
        def dfs(r: int, c:int) -> None:
            if not (0<= r < rows and 0 <= c < cols) or grid[r][c]== "0" :
                return None
            grid[r][c] = "0"
            for dr, dc in directions:
                dfs(r+dr, c+dc)
            return None

        if not grid or not grid[0]:
            return 0

        rows = len(grid)
        cols = len(grid[0])
        directions = [(0,1),(1,0),(-1,0),(0,-1)]
        count = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    dfs(r,c)
                    count += 1

        return count










        # '''

        # def:
        #         value = 0
        #         for i,j in fdirections
        #             nr, nc isvalid
        #             dfs(nrm nc)

        # iterate over th rows
        #     iterate over cols
        #         if r,c in visited and ==1
        #             count +=1
        #             dfs(r,c)
        # return count

        # '''


        # directions = [(1,0),(-1,0),(0,-1),(0,1)]

        
        # def dfs(r,c):

        #     grid[r][c] = 0

        #     for dr, dc in directions:
        #         nr, nc = r+dr, c+dc
        #         if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
        #             dfs(nr, nc)



        # rows = len(grid)
        # cols = len(grid[0]) 
        # count = 0
        # for i in range(rows):
        #     for j in range(cols):
        #         if grid[i][j] == "1":
        #             dfs(i,j)
        #             count += 1
        # return count

        












        # # '''

        # # iterate over the each cell and 
        # # if it not visisted, do dfs
        
        # # dfs
        # #     mark it as visistde , 2
        # #     iterate over the neighbours and it is land and not visited
        # #     dfs(cell)
        # # '''
        # # directions = [(1,0),(0,1),(-1,0),(0,-1)]
        # # rows = len(grid)
        # # cols = len(grid[0])
        # # def dfs(r,c):

        # #     grid[r][c] = "2"

        # #     for dr, dc in directions:

        # #         nr, nc = r + dr, c + dc
        # #         if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
        # #             dfs(nr, nc)

        # # result = 0
        # # for i in range(rows):
        # #     for j in range(cols):
        # #         if grid[i][j] == "1":
        # #             dfs(i,j)
        # #             result += 1

        # # return result





       
       