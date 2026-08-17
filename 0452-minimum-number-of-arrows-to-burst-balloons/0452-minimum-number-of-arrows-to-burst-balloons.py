class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        '''
        we need to choose maximum overlapping intervals



        sort the ballons with end

        end

        [1,3], [2,4], [2,5]
        [1,5]

        merging intervals, we need no of intervals left

        sort by start 

        add to the result array
        return len(array)

        '''

        result = []
        points.sort()
        for point in points:
            if result and point[0] <= result[-1][1]:
                result[-1][1] = min(point[1], result[-1][1])
            else:
                result.append(point)
        return len(result)

        