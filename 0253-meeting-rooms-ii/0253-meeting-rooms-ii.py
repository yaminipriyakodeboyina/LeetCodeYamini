import heapq
class Solution:
    def minMeetingRooms(self, intervals: List[List[int]]) -> int:



        '''
        interals

        max meeting that happening at same time is ans

        brute force O(n^2)

        heap

        sort the intervals with start

        itearte over them

            heap and the meeting compelted by the start
                pop from the heap
            add end time to heap
            store the length heap it is max so far
        return max

        Tc nlogn+ nlogn
        sc O(n)

        '''

        # intervals.sort()
        # heap = []
        # result = 0
        # for interval in intervals:

        #     start, end = interval[0], interval[1]

        #     while heap and heap[0] <= start:
        #         heapq.heappop(heap)

        #     heapq.heappush(heap, end)

        #     result = max(result, len(heap))
        # return result

        '''


        events.append((start, 1))
        eventsappend((end,-1))

        sort the events

        iterate over them
            count

            max count
        return count


        _______



        '''
        events = []
        for interval in intervals:
            start, end = interval[0], interval[1]

            events.append((start,1))
            events.append((end, -1))

        events.sort()
        rooms = 0
        result = 0
        for event in events:
            rooms += event[1]
            result = max(result, rooms)
        return result






        # '''
        # sort the intervals with start time
        # heap = []

        # iterate through the intervals:
        #     while heap and heap[0]< start:
        #         heap.pop
        #     heap push the new interval

        #     result = max(result, len(heap)) no iof rooms occupied
        # retrun rooms
    
        # '''

        # intervals.sort()
        # heap = []
        # result = 0
        # for interval in intervals:

        #     while heap and heap[0] <= interval[0]:
        #         heapq.heappop(heap)

        #     heapq.heappush(heap, interval[1])
        #     result = max(result, len(heap))
        # return result

            



















        
        
        # # '''
        # # intervals

        # # intervals.sort

        # # iterate over the intervals:
        # #     interaval start > end of the smallest 
        # #         pop the heap
        # #     assign a interaval
        # #         push the end time of the interval
        # #     result = max(len(heap), result)
        # # return result

        # # Time complexity n logn
        # # Space complexity n

        # # '''

        # # intervals.sort()
        # # heap = []
        # # result = 0
        # # for interval in intervals:

        # #     start, end = interval[0], interval[1]

        # #     while heap and heap[0] <= start:
        # #             heapq.heappop(heap)
        # #     heapq.heappush(heap, end)
        # #     result = max(result, len(heap))
        # # return result
