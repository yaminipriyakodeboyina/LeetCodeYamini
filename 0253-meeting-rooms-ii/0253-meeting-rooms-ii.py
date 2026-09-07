class Solution:
    def minMeetingRooms(self, intervals: List[List[int]]) -> int:
        
        '''
        intervals

        intervals.sort

        iterate over the intervals:
            interaval start > end of the smallest 
                pop the heap
            assign a interaval
                push the end time of the interval
            result = max(len(heap), result)
        return result

        Time complexity n logn
        Space complexity n

        '''

        intervals.sort()
        heap = []
        result = 0
        for interval in intervals:

            start, end = interval[0], interval[1]

            while heap and heap[0] <= start:
                    heapq.heappop(heap)
            heapq.heappush(heap, end)
            result = max(result, len(heap))
        return result
