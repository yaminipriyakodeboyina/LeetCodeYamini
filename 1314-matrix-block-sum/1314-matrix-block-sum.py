class Solution:
    def matrixBlockSum(self, mat: List[List[int]], k: int) -> List[List[int]]:
        
        '''
        window k

        0,0     0,1     0,2

        1,0     1,1     1,2

        2,0     2,1     2,2


        

        for i in range(len(mat)):
            for j in range(len(mat[0])):




        '''

        rows = len(mat)
        cols = len(mat[0])

        prefix = [[0]*(cols+1) for i in range(rows+1)]


        for i in range(1, rows+1):
            for j in range(1, cols+1):
                prefix[i][j] = prefix[i-1][j]+prefix[i][j-1]- prefix[i-1][j-1]+mat[i-1][j-1]


            
        

        for row in range(rows):
            for col in range(cols):
                row1 = max(0, row-k)
                col1 = max(0, col-k)

                row2 = min(rows-1, row+k)
                col2 = min(cols-1, col+k)

                mat[row][col] = prefix[row2+1][col2+1] - prefix[row1][col2+1] - prefix[row2+1][col1] + prefix[row1][col1]
        return mat