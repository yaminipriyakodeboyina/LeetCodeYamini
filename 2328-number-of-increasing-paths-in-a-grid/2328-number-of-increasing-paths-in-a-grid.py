class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:

        def getDirections():
            return [(0,1),(1,0),(-1,0),(0,-1)]
        def dfs(r,c):
            if memo[r][c] != 0:
                return memo[r][c]
            path = 1

            for x,y in getDirections(): # 
                nr, nc = r+x, c+y
                if -1 < nr <rows and -1 < nc < cols and grid[r][c] < grid[nr][nc]: #3
                    path += dfs(nr,nc) # dfs(1,1) = 1+ dfs(3)+ dfs(4) = 1+ 1  +1 = 3, 2, 2,1
            memo[r][c] = path
            return path


        if len(grid)==0 or len(grid[0]) ==0:
            return 0
        rows = len(grid) # 2
        cols = len(grid[0]) # 2
        result = 0
        memo = [[0] * cols for _ in range(rows)] #
        for r in range(rows): 
            for c in range(cols):
                result += dfs(r,c) #  

        return result % ((10**9)+7)


# dfs
# def dfs(r,c)
#   if memo[r][c] != 0:
#       return memo[r][c]
#   paths =1
#   
#   for x,y in directions
#       if 0< nr < rows and 0 < nc < cols:
#           nr,nc = r+x, r+y
#           paths += dfs(nr, nc))
#   memo[r][c] = paths
#   return paths  


# rows  = len(grid)
#cols = len(grid[0]])
# results
# for r in range(rows)
# for c in range(cols)
#   result = result+ dfs(r,c)
# return result%(10**9+7)
        