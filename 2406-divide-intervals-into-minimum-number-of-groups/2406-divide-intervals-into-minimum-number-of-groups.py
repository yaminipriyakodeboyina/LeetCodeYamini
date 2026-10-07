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
        nlogn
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


        # events = []


        # for interval in intervals:
            
        #     num, from_, to = interval

        #     events.append((from_, num))
        #     events.append((to_, -num))

        # events.sort()
        # passengers = 0
        # max_passengers = 0
        
        # for event in events:

        #     passengers += event[1]

        #     max_passengers = max(passengers, max_passengers)
        #     if max_passengers > capacity:
        #         return False
        
        # return True


        