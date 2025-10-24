class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maximum = 0
        nei = [(-1,0),(1,0),(0,1),(0,-1)]
        m,n = len(grid), len(grid[0])
        
        def valid(a,b):
            if a < 0 or a > m-1 or b <0 or b > n-1:
                return False
            return True
        
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    continue
                stack = [(i,j)]
                area = 1
                grid[i][j] = 0
                while stack:
                    (r,c) = stack.pop()
                    for x,y in nei:
                        if valid(r+x,c+y) and grid[r+x][c+y] == 1:
                            grid[r+x][c+y] = 0
                            area += 1
                            stack.append((r+x,c+y))
                
                maximum = max(maximum,area)
        return maximum