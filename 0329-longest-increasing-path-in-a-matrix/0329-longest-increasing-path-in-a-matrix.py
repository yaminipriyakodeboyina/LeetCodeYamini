class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:


        '''
        m*n

        left, right, up and down
        return length if the longest increasing path in matrix

        dfs:
            result = 0
            for nei cells which are greater
                result = max(result, dfs(i,j))
            return result +1
            

        '''
        @cache
        def dfs(r,c):
            result = 0
            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                if 0 <= nr < m and 0 <= nc < n and  matrix[r][c] < matrix[nr][nc]:
                    result = max(result, dfs(nr,nc))
            return result+1


        m = len(matrix)
        n = len(matrix[0])
        directions = [(1,0),(0,1),(-1,0),(0,-1)]
        if m == 0 or n ==0:
            return 0
        result = 1
        for i in range(m):
            for j in range(n):
                result = max(result, dfs(i,j))
        return result
















#         '''
#         @cache
#         dfs(r,c) will givethe longest Increasing path from r,c
#             result = 1
#             for neighbors (left, right, up, down) which are valid and have increasing value
#                 max(result, 1+dfs(nr,nc))
#             return result
        
#         max_val = float("-inf")
#         iterate over each cell
#             max_val = max(max_val, dfs(cell))
#         return max_call
#         TC O(n*m) iterating through all cells
#         SC O(n*m) recursion stack + cache
#         '''
#         @cache
#         def dfs(r,c):
#             result = 1
#             for dr, dc in directions:
#                 nr = r + dr
#                 nc = c + dc
#                 if 0 > nr or nr >= m or 0 > nc or nc >= n or matrix[nr][nc] <= matrix[r][c]:
#                     continue
#                 result = max(result, 1+dfs(nr, nc))
#             return result

#         m = len(matrix)
#         n = len(matrix[0])
#         directions = [(1,0),(-1,0),(0,1),(0,-1)]
#         max_val = float("-inf")
#         for i in range(m):
#             for j in range(n):
#                 max_val = max(max_val, dfs(i,j))
#         return max_val

# '''
# 01
# 03
#             dfs(0,0)  3

#         dfs(0,1) 2

#         dfs(1,1)  1

#         ans = 3

# '''




# #         '''
# #         dp(0,0)

# #         dp(r,c)

# #         dfs and find longest increasing path


# #         iterate over each cell
# #             dfs
# #             keep track the longest
# #         @cache
# #         dfs
# #         iterate over the 4 directions
# #         filter ouut of box dimensions
# #         filter non increasing cells
# #         initialize 1 as resukt
# #         do 1+dfs for valid cells
# #         result = max(result, 1+dfs(next valid cell))
# #         return result
        
# #         TC O(m*n)
# #         SC O(m*n)

# #         []
# #         [[]]
# #         [[1,2]]
# #         [[1,2],[1,3]]

# #         '''
# #         @cache
# #         def dfs(r,c):
# #             result = 1

# #             for dr, dc in directions:
# #                 nr, nc = r+dr, c+dc

# #                 if 0 > nr or nr >= m or 0 > nc or nc >= n or matrix[r][c] >= matrix[nr][nc]:
# #                     continue
# #                 result = max(result, 1+dfs(nr, nc))
# #             return result # 1

# #         if not matrix or not matrix[0]:
# #             return 0

# #         m = len(matrix)
# #         n = len(matrix[0])
# #         max_val = float("-inf")
# #         directions = [[1,0],[-1,0],[0,1],[0,-1]]
# #         for i in range(m):
# #             for j in range(n):
# #                 max_val = max(max_val, dfs(i,j))
# #         return max_val

# #         '''
# #         [[1,2][1,3]]
# #         1   2
# #         1   3 

# #             dfs(0,0)= 1+1+1 = 3
# #     1+dfs(0,1)=1+1
# # 1+dfs(1,1)= 1+0

# # max_val = 3




# #         [] = 0
# #         [[]] = 0

# #         [[1,2]]

# #         m       n       result
# #         1       2           
# #                     dfs(0,0) 1+dfs(0,1) = 2
# #     dfs(0,1) 1
# #                     dfs(0,1) = 0
# #         max_val = 2

             
# #         '''






















# # #         '''
# # #         m*n matrix

# # #         increasing path

# # #         dp(0,0)
# # #         dp(0,1)


# # #         iterate over all the cells in m*n matrix
# # #             dp(cell)
# # #         dp:
# # #             ietrate ovell the four directions
# # #                 choose only increasing path and bactracking
# # #                 keep track of longest and return
# # #         use cache, to avoid repeat calculation

# # #         longest is the global variable

# # #         O(m*n)
# # #         O(m*n)
# # #         '''
# # #         @cache
# # #         def dp(x,y): # 0,0
# # #             result = 1
# # #             for dx, dy in directions:
# # #                 nx,ny = x+dx,y+dy
# # #                 if 0 > nx or nx >= m or 0 > ny or ny >= n or matrix[nx][ny] <= matrix[x][y]:
# # #                     continue
# # #                 result = max(result,1+dp(nx,ny))
# # #             return result


# # #         m = len(matrix)
# # #         n = len(matrix[0])
# # #         directions = [[-1,0], [1,0],[0,1],[0,-1]]
# # #         max_val = float("-inf")
# # #         for i in range(m):
# # #             for j in range(n):
# # #                 max_val = max(dp(i,j),max_val)

# # #         return max_val


# # #         '''
# # #         12
# # #         11

# # #         max_val     direction 
# # #         -inf           -1,0
        
        
        

# # #         dp(0,0) 1+dp(0,1) = 2
# # # -1,0    1,0   0,1      0,-1
# # # 0       0       1       0

# # # 2

# # # '''










# # # #         '''
# # # #         from functools import cache

# # # # class Solution:
# # # #     def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
# # # #         rows = len(matrix)
# # # #         cols = len(matrix[0])

# # # #         directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

# # # #         @cache
# # # #         def dfs(r, c):
# # # #             best = 1

# # # #             for dr, dc in directions:
# # # #                 nr, nc = r + dr, c + dc

# # # #                 if (
# # # #                     0 <= nr < rows and
# # # #                     0 <= nc < cols and
# # # #                     matrix[nr][nc] > matrix[r][c]
# # # #                 ):
# # # #                     best = max(best, 1 + dfs(nr, nc))

# # # #             return best

# # # #         ans = 0
# # # #         for r in range(rows):
# # # #             for c in range(cols):
# # # #                 ans = max(ans, dfs(r, c))

# # # #         return ans


# # # #         Time: O(m * n)
# # # #         Space: O(m * n)
# # # #         '''
        