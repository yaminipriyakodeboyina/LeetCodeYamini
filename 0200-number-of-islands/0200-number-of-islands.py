class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:


        '''
        1

        10
        01

        1   0   0
        0   1   0
        0   0   1

       
        iterate over the cells
            if cells is "1" and not in viosited 
                mark it as visisted and do dfs
                count +=1
        return count

        dfs:
            mark grid[r][c] = 0

            iterate over the nei
                if not in visited 
                    dfs(nei_node)


        TC O(n+e) SC O(n)    

        '''


        def dfs(r,c):

            grid[r][c] = "0"


            for dr, dc in directions:
                nr, nc = r+dr,c+dc

                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == "1":
                    dfs(nr,nc)


        if not grid or not grid[0]:
            return 0

        count = 0

        m = len(grid)
        n = len(grid[0])
        directions = [(1,0),(0,1),(0,-1),(-1,0)]

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    dfs(i,j)
                    count+=1
        return count

        '''
        "1" -> "0"
        
        dfs call        count 
        dfs(0,0)           1

        1   0
        0   0
        0   1

        0   0
        1   0
        0   1



        m   n   dfs calls     count
        3   2     dfs(0,0)      1
                  dfs(1,0)      

                  dfs(2,1)      2


        ans = 2



        

        "
        '''

























    #     nei = [[1,0], [-1,0], [0,1], [0,-1]]

    #     def dfs(i,j):
    #         for x,y in nei:
    #             newi, newj = i+x, j+y
    #             if 0 <= newi <len(grid) and 0 <= newj <len(grid[0]) and grid[newi][newj] != "0":
    #                 grid[newi][newj] = "0"
    #                 dfs(newi, newj)
    #     ans =0
    #     for row in range(len(grid)):
    #         for col in range(len(grid[0])):
    #             if grid[row][col] == "1":
    #                 grid[row][col] = "0"
    #                 ans +=1
    #                 dfs(row,col)
                    
    #     return ans



    # '''
    # neighbors =[[1,0],[0,1], [-1,0],[0,-1]]
    # def dfs(i,j):
        
    #     if r < 0 or c < 0 or r> len(grid) or c > len(grid[0])  or grid[r][c] != 1:
    #         return
    #     grid[r][c] = 1

    #     dfs(r+1,c)
    #     dfs(r, c+1)
    #     dfs(r-1, c)
    #     dfs(r, c-1)
        



    # count = 0
    # for i in range(len(grid)):
    #     for j in range(len(grid[0])):
    #         if grid[i][j] == 1:
    #             grid[i][j] = 2
    #             dfs(i,j)
    #             count += 1
    
    # '''

        