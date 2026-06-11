class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        '''
        
        '''
        rows = len(matrix)
        cols = len(matrix[0])
        max_area = 0
        for i in range(rows-1,-1,-1):
            for j in range(cols-1,-1,-1):
                if matrix[i][j] == "1":
                    if i == rows-1 or j == cols-1:
                        matrix[i][j] = 1
                        max_area = max(max_area, matrix[i][j]*matrix[i][j])
                    else:
                        sub = min(int(matrix[i][j+1]), matrix[i+1][j+1], matrix[i+1][j])
                        matrix[i][j] = sub+1
                        max_area = max(max_area, matrix[i][j]*matrix[i][j])
                else:
                    matrix[i][j] = 0
        return max_area



        