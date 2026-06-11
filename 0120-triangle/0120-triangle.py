class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:

        '''
            3
        1       4
    2       4       6


        '''
        rows = len(triangle)
        for row in range(rows-2,-1,-1):
            next_row = row+1
            for col in range(len(triangle[next_row])-1):
                triangle[row][col] += min(triangle[next_row][col], triangle[next_row][col+1])
        return triangle[0][0]
            




    #     '''
    #             2
    #         3       4
    #     1       4       6
    # 4       6       0       1


    #     '''

    #     parent = {}
    #     for row in range(len(triangle)-2, -1, -1):
    #         long_row = row+1 # 3
    #         for j in range(len(triangle[long_row])-1): # 0, 1, 2
    #             min_val = min(triangle[long_row][j], triangle[long_row][j+1]) # 
    #             if triangle[long_row][j] < triangle[long_row][j+1]:
    #                 triangle[row][j] = triangle[long_row][j] + triangle[row][j]
    #                 parent[(row,j)] = (long_row,j)
    #             else:
    #                 triangle[row][j] = triangle[long_row][j+1] + triangle[row][j]
    #                 parent[(row,j)] = (long_row,j+1)

    #     p = (0,0)
    #     result = []
    #     while p in parent:
    #         result.append(p)
    #         p = parent[p]
    #     result.append(p)
    #     print(result)
    #     return triangle[0][0]




        