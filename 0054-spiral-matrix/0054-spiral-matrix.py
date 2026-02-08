class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:

        def FindDirection(i,j, direction):
            if direction == "right"  :
                if j+1 > len(matrix[0]) - 1 or matrix[i][j+1] == 101:
                    return "down"
            elif direction == "down":
                if i+1 > len(matrix)-1 or matrix[i+1][j] == 101:
                    return  "left"
            elif direction == "left":
                if j-1 < 0 or matrix[i][j-1] == 101:
                    return "up"
            elif direction == "up":
                if i-1 < 0 or matrix[i-1][j]== 101:
                    return "right"
            return "done"
        def isvalid(i,j):
            if i<0 or i > len(matrix)-1:
                return False
            elif j<0 or j>len(matrix[0])-1:
                return False
            elif matrix[i][j]==101:
                return False
            return True
        def next(i,j, direction):
            if direction == "up":
                return i-1,j
            elif direction == "down":
                return i+1,j
            elif direction =="right":
                return i,j+1
            elif direction == "left":
                return i,j-1

        direction = "right"
        i,j = 0,0
        result =[]
        while direction != "done":
            result.append(matrix[i][j])
            matrix[i][j]=101
            nexti, nextj = next(i,j, direction)
            if isvalid(nexti, nextj):
                i,j = nexti, nextj
            else:
                direction = FindDirection(i,j, direction)
                nexti, nextj = next(i,j, direction)
                
                if isvalid(nexti, nextj):
                    i,j = nexti, nextj
                else:
                    return result
        return result
                










        # i=0
        # j=0
        # l=[]
        # cols=len(matrix[0])
        # rows=len(matrix)
        # up=0
        # down=rows-1
        # left=0
        # right=cols-1
        # i=0
        # j=0
        # while len(l)<rows*cols:
        #     for j in range(left,right+1):
        #         l.append(matrix[up][j])
        #     for i in range(up+1,down+1):
        #         l.append(matrix[i][right])
        #     if up != down:
        #         for j in range(right-1,left-1,-1):
        #             l.append(matrix[down][j])
        #     if left != right:
        #         for i in range(down-1,up,-1):
        #             l.append(matrix[i][left])
        #     up=up+1
        #     down=down-1
        #     left=left+1
        #     right=right-1
                
        # return l
                