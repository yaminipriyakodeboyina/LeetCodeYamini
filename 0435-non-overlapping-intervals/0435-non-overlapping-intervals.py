class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:

        '''
        sort with end to greedily save more intervals

        write = 0

        for j in 1, :
            < end:
            count+1
            else:
                write=j
        return count


        '''
        n = len(intervals)
        if n==0:
            return 0
        
        intervals.sort(key=lambda x:x[1])

        prev = 0
        count = 0
        for current in range(1,n):
            if intervals[current][0] < intervals[prev][1]:
                count +=1
            else:
                prev = current
        return count

        
        