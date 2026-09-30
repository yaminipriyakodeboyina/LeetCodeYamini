class Solution:
    def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:

        '''


        pair wise disjoin and sorted

        1,3 and 2,4

        [2,3]

        i = 0

        j = 0

        while i<nand j < m:
            compare i and j
            endi < startj:
                i++
            else:
                endi > startj
                    interset
                    min(starti, startj) min(endi,endj)
                    appedb to result
                
            apped

        O(n+m)

        O(1)

        [a1,b1]
                    [a2,b2]

                    [a1,b1]
        [a2,b2]

        [a1,    b1]
            [a2     b2]

            [a1     b1]
        [a2     b2]


        [a1                 b1]

            a2      b2

             a1  b1
        [a2         b2]
           
        '''


        i = 0

        j = 0   

        n = len(firstList)
        m = len(secondList)
        result = []

        while i < n and j < m:
            
            starti, endi = firstList[i]
            startj, endj = secondList[j]

            max_start, min_end = max(starti, startj), min(endi, endj)

            if max_start <= min_end:
                result.append([max_start, min_end])

            if endi < endj:
                i+=1
            else:
                j+=1
                
        return result


























    #         i,j = 0,0
    #         result = []
    #         while i < len(firstList) and j < len(secondList):
    #             max_start = max(firstList[i][0], secondList[j][0])
    #             min_end = min(firstList[i][1], secondList[j][1])

    #             if max_start <= min_end:
    #                 result.append([max_start, min_end])
    #             if firstList[i][1] < secondList[j][1]:
    #                 i+=1
    #             else:
    #                 j+=1

    #         return result




    # #     '''
    # #     [1,3], [7,10]
    # #     [2,4], [5,9]

    # #     min 1, 4
    # #     [2,3], [7,9]


    # #     i           j       xi,yi      xj,yi      xk,yk             result
    # #     0           0       [1,3]       [2,4]       [2,3]               [2,3]
    # #     1           0       [7,10]       [2,4]      
    # #     1           1        [7,10]       [5,9]     [7,9]                [7,9]
    # #     1           2
    # #     '''

    # #     i = 0
    # #     j = 0

    # #     first_length = len(firstList)
    # #     second_length = len(secondList)
    # #     result = []

    # #     while i < first_length and j < second_length:

    # #         xi, yi = firstList[i]
    # #         xj, yj = secondList[j]

            
    # #         xk, yk = max(xi,xj), min(yi,yj)
            
    # #         result.append([xk,yk])
    # #         if yk == yi:
    # #             i+=1
    # #         else:
    # #             j+=1
    # #     return result



        









    # # #     intervals1 = firstList
    # # #     intervals2 = secondList
    # # #     l1 = len(intervals1) # [[1, 4], [5, 6], [9, 10]],  # 3
    # # #     l2 = len(intervals2) # [[2, 4], [8, 9]] # 2
    # # #     if l1==0 or l2 == 0:
    # # #         return []
    # # # # 9 <=8<= 10 or 2<=9<=7
    # # #     result = [] # [2,4] [5, 6],  [9,9]
    # # #     i, j = 0,0 # 0, 0
    # # #     while i < l1 and j < l2:  # 
    # # #         maxStart = max(intervals1[i][0], intervals2[j][0])
    # # #         minEnd = min(intervals1[i][1], intervals2[j][1])
    # # #         if maxStart <= minEnd:
    # # #             result.append([maxStart, minEnd])
    # # #         if intervals1[i][1] < intervals2[j][1]: # 10 < 7
    # # #             i +=1
    # # #         else: # 10>7
    # # #             j +=1
    # # #     return result

