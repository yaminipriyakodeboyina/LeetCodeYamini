class Solution:
    def generate(self, numRows: int) -> List[List[int]]:

        '''
        result = [[1]]
        result[-1]
        4 rows
        i=0
        array
        result.append(array)
        retunr result

            1
        1       1
    1       2       1
1       3       3       1
        '''

        result = [[1]]

        for i in range(numRows-1):
            row = []
            last_row = result[-1]
            row.append(last_row[0])
            for j in range(len(last_row)-1):
                row.append(last_row[j]+last_row[j+1])
            row.append(last_row[-1])
            result.append(row)
        return result




























        #  numRows == 1 return adding 1
        # calculate with previous and add to list
        # def cal(l):
        #     for i in range(len(l))
        
        # if numRows == 0:
        #     return [] 
        # result = [[1]]
        # if numRows == 1:
        #     return result
        # for i in range(1,numRows):
            