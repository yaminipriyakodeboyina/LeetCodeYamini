class Solution:
    def canAttendMeetings(self, intervals: list[list[int]]) -> bool:

        '''
        sort with start

        iterate ober the intervals:
            end > start:
            returnfalse
        return True
        '''

        intervals.sort()

        end = float("-inf")

        for interval in intervals:
            if end > interval[0]:
                return False
            else:
                end = interval[1]
        return True
            
        