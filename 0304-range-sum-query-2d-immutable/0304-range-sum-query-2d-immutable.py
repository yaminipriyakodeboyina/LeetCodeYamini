class NumMatrix:

    def __init__(self, matrix: List[List[int]]):

        self.matrix = matrix
        self.rows = len(matrix)
        self.cols = len(matrix[0])
        self.prefix = [[0]*self.cols for _ in range(self.rows)]

        self.prefix[0][0] = self.matrix[0][0]
        for col in range(1,self.cols):
            self.prefix[0][col] = self.prefix[0][col-1] + self.matrix[0][col]

        for row in range(1,self.rows):
            self.prefix[row][0] = self.prefix[row-1][0] + self.matrix[row][0]

        for row in range(1, self.rows):
            for col in range(1, self.cols):
                self.prefix[row][col] = self.prefix[row-1][col] +self.prefix[row][col-1]-self.prefix[row-1][col-1]+self.matrix[row][col]
        

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        result = self.prefix[row2][col2]
        if row1 > 0:
            result -= self.prefix[row1-1][col2]
        
        if col1 > 0:
            result -= self.prefix[row2][col1-1] 
        if row1 >0 and col1 >0:    
            result += self.prefix[row1-1][col1-1]

        return result


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)


'''


row1, col1          row1, col2




row2, col1         row2, col2
'''