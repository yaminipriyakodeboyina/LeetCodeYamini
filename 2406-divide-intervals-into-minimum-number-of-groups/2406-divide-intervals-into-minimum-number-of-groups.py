class Solution:
    def minGroups(self, intervals: List[List[int]]) -> int:


        '''
        sort intervals with start

        iterate over the intervals

            while ehap and heap[0] < start:
                heapop
            heap push
            store max heap lean
        return heap len
        '''

        intervals.sort()

        heap = []
        result = 0
        for interval in intervals:

            while heap and heap[0] < interval[0]:
                heapq.heappop(heap)
            
            heapq.heappush(heap, interval[1])
            result = max(result, len(heap))
        return result


        # intervals.sort(key = lambda x:x[0])
        # heap = []
        # result = 0
        # for start, end in intervals:
        #     if heap and heap[0] < start:
        #         heapq.heappop(heap)
        #     heapq.heappush(heap, end)
        #     result = max(result, len(heap))
        # return result
        