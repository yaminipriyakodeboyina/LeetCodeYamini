class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:



        def dfs(r,c):
            
            result = 1
            grid[r][c] = 0

            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                    result += dfs(nr, nc)
            return result


        if not grid or not grid[0]:
            return 0

        max_area = 0

        m = len(grid)
        n = len(grid[0])
        directions = [(1,0),(0,1),(0,-1),(-1,0)]

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    max_area = max(max_area, dfs(i,j))
        return max_area






        # def dfs(r,c):

        #     grid[r][c] = 0
        #     area = 1

        #     for dr, dc in directions:
        #         nr, nc = r+dr,c+dc

        #         if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
        #             area += dfs(nr,nc)
        #     return area


        # if not grid or not grid[0]:
        #     return 0

        # max_area = 0

        # m = len(grid)
        # n = len(grid[0])
        # directions = [(1,0),(0,1),(0,-1),(-1,0)]

        # for i in range(m):
        #     for j in range(n):
        #         if grid[i][j] == 1:
        #             max_area = max(max_area, dfs(i,j))
        # return max_area


        # '''
        # 0   0
        # 0   0

        # [0,0,1,0,0,0,0,1,0,0,0,0,0],
        # [0,0,0,0,0,0,0,1,1,1,0,0,0],
        # [0,1,1,0,1,0,0,0,0,0,0,0,0],
        # [0,1,0,0,1,1,0,0,1,0,1,0,0],
        # [0,1,0,0,1,1,0,0,1,1,1,0,0],
        # [0,0,0,0,0,0,0,0,0,0,1,0,0],
        # [0,0,0,0,0,0,0,1,1,1,0,0,0],
        # [0,0,0,0,0,0,0,1,1,0,0,0,0]]

        # '''






        # # maximum = 0
        # # nei = [(-1,0),(1,0),(0,1),(0,-1)]
        # # m,n = len(grid), len(grid[0])
        
        # # def valid(a,b):
        # #     if a < 0 or a > m-1 or b <0 or b > n-1:
        # #         return False
        # #     return True
        
        # # for i in range(m):
        # #     for j in range(n):
        # #         if grid[i][j] == 0:
        # #             continue
        # #         stack = [(i,j)]
        # #         area = 1
        # #         grid[i][j] = 0
        # #         while stack:
        # #             (r,c) = stack.pop()
        # #             for x,y in nei:
        # #                 if valid(r+x,c+y) and grid[r+x][c+y] == 1:
        # #                     grid[r+x][c+y] = 0
        # #                     area += 1
        # #                     stack.append((r+x,c+y))
                
        # #         maximum = max(maximum,area)
        # # return maximum