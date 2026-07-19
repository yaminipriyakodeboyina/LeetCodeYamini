class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:


        '''
        m*n matrix

        increasing path

        dp(0,0)
        dp(0,1)


        iterate over all the cells in m*n matrix
            dp(cell)
        dp:
            ietrate ovell the four directions
                choose only increasing path and bactracking
                keep track of longest and return
        use cache, to avoid repeat calculation

        longest is the global variable

        O(m*n)
        O(m*n)
        '''
        @cache
        def dp(x,y): # 0,0
            result = 1
            for dx, dy in directions:
                nx,ny = x+dx,y+dy
                if 0 > nx or nx >= m or 0 > ny or ny >= n or matrix[nx][ny] <= matrix[x][y]:
                    continue
                result = max(result,1+dp(nx,ny))
            return result


        m = len(matrix)
        n = len(matrix[0])
        directions = [[-1,0], [1,0],[0,1],[0,-1]]
        max_val = float("-inf")
        for i in range(m):
            for j in range(n):
                max_val = max(dp(i,j),max_val)

        return max_val


        '''
        12
        11

        max_val     direction 
        -inf           -1,0
        
        
        

        dp(0,0) 1+dp(0,1) = 2
-1,0    1,0   0,1      0,-1
0       0       1       0

2

'''










#         '''
#         from functools import cache

# class Solution:
#     def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
#         rows = len(matrix)
#         cols = len(matrix[0])

#         directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

#         @cache
#         def dfs(r, c):
#             best = 1

#             for dr, dc in directions:
#                 nr, nc = r + dr, c + dc

#                 if (
#                     0 <= nr < rows and
#                     0 <= nc < cols and
#                     matrix[nr][nc] > matrix[r][c]
#                 ):
#                     best = max(best, 1 + dfs(nr, nc))

#             return best

#         ans = 0
#         for r in range(rows):
#             for c in range(cols):
#                 ans = max(ans, dfs(r, c))

#         return ans


#         Time: O(m * n)
#         Space: O(m * n)
#         '''
        