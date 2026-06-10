class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:

        '''
                2
            3       4
        1       4       6
    4       6       0       1


        '''


        for row in range(len(triangle)-2, -1, -1):
            long_row = row+1 # 3
            for j in range(len(triangle[long_row])-1): # 0, 1, 2
                min_val = min(triangle[long_row][j], triangle[long_row][j+1]) # 
                triangle[row][j] = min_val + triangle[row][j]
        return triangle[0][0]




        