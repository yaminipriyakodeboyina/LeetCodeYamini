class Solution:
    def minMeetingRooms(self, intervals: List[List[int]]) -> int:
        
        '''
        O(n^2)

        heap
        count =0
        ietrate over the meetings
        heap
        '''


        result = 0

        heap = []
        intervals.sort(key = lambda x:x[0])
        for x,y in intervals:
            while heap and heap[0] <= x:
                heapq.heappop(heap)    
            heapq.heappush(heap,y)
            result = max(result, len(heap))
        return result
        