class Solution:
    def minFallingPathSum(self, matrix: List[List[int]]) -> int:
        @cache
        def dp(row, col):
            if row == len(matrix)-1:
                return matrix[row][col]
            
            if col == 0:
                ans = min(dp(row+1, col), dp(row+1,col+1))
            elif col == len(matrix[0])-1:
                ans = min(dp(row+1, col-1), dp(row+1, col))
            else:
                ans = min(dp(row+1, col-1), dp(row+1, col), dp(row+1, col+1))
            return ans + matrix[row][col]
        
        result =float("inf")
        for i in range(len(matrix[0])):
            result = min(result, dp(0,i))
        return result
            
            