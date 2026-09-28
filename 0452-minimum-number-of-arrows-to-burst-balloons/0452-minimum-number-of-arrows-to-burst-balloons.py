class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:


        '''
        sort by start

        result = add first interval

        for i in 1:n:

            if prev end <= start:
                result[-1][end] = min(end, prev end)
            else:
                result.appen(inetrval[1])
        return len(result)

        '''

        # points.sort()
        # result = []

        # for point in points:
        #     if not result:
        #         result.append(point)
        #     else:
        #         if result[-1][1] >= point[0]:
        #             result[-1][1] = min(result[-1][1], point[1])
        #         else:
        #             result.append(point)
        # return len(result)


        points.sort(key = lambda x:x[1])


        end = points[0][1]
        arrow = 1
        for point in points[1:]:
            if point[0] > end:
                arrow +=1
                end = point[1]
        return arrow
            





        # '''
        # we need to choose maximum overlapping intervals



        # sort the ballons with end

        # end

        # [1,3], [2,4], [2,5]
        # [1,5]

        # merging intervals, we need no of intervals left

        # sort by start 

        # add to the result array
        # return len(array)

        # '''

        # result = []
        # points.sort()
        # for point in points:
        #     if result and point[0] <= result[-1][1]:
        #         result[-1][1] = min(point[1], result[-1][1])
        #     else:
        #         result.append(point)
        # return len(result)

        