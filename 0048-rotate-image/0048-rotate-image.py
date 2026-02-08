class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """ 
        # diagnol
        for i in range(len(matrix)):
            for j in range(i+1,len(matrix[0])):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        # print(matrix)
        for i in range(len(matrix)):
            first = 0
            last = len(matrix[0]) - 1
            while first < last:
                matrix[i][first], matrix[i][last] = matrix[i][last], matrix[i][first]
                first += 1
                last -= 1
        return matrix




        # reflect