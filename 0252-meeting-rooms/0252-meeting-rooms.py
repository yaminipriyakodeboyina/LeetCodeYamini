class Solution:
    def canAttendMeetings(self, intervals: list[list[int]]) -> bool:

        '''
        sort with start

        iterate ober the intervals:
            end > start:
            returnfalse
        return True
        '''

        # intervals.sort()

        # end = float("-inf")

        # for interval in intervals:
        #     if end > interval[0]:
        #         return False
        #     else:
        #         end = interval[1]
        # return True

        '''
        interval

        sort the meeting

        end <=start
        return true

        return False
        O(nlogn)
        O(n)

        '''

        if not intervals:
            return True

        intervals.sort()

        prev_end = 0

        for interval in intervals:
            start = interval[0]
            end = interval[1]

            if prev_end <= start:
                prev_end = end
            else:
                return False
        return True

        
            
        