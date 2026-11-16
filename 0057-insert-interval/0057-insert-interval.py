class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:


        '''
        find the insert position
        insert to the list

        merge intervals

        '''
       

        n = len(intervals)

        i = 0
        result = []
        start, end = newInterval

        while i < n and intervals[i][1] < start:
            result.append(intervals[i])
            i += 1
        

        while i < n and end >= intervals[i][0]:
            start = min(start, intervals[i][0])
            end = max(end, intervals[i][1])
            i += 1
        
        result.append([start, end])


        while i < n:
            result.append(intervals[i])
            i += 1
        return result
