class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:


        '''
        find the insert position
        insert to the list

        merge intervals

        '''
        if not intervals:
            return [newInterval]

        i = 0

        while i < len(intervals) and intervals[i][0] < newInterval[0]:
            i += 1

        intervals.insert(i, newInterval)

        result = []

        i = 0

        while i < len(intervals):
            if not result or result[-1][1] < intervals[i][0]:
                result.append(intervals[i])
            else:
                result[-1][1] = max(result[-1][1], intervals[i][1])
            i+=1

        return result

        