class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        nei = [[1,0], [-1,0], [0,1], [0,-1]]

        def dfs(i,j):
            for x,y in nei:
                newi, newj = i+x, j+y
                if 0 <= newi <len(grid) and 0 <= newj <len(grid[0]) and grid[newi][newj] != "0":
                    grid[newi][newj] = "0"
                    dfs(newi, newj)
        ans =0
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == "1":
                    grid[row][col] = "0"
                    ans +=1
                    dfs(row,col)
                    
        return ans
        