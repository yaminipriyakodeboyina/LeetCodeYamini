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
         if in interval = [id, start, end]
         result id -> car
        '''

        # free_room = []
        # intervals.sort()
        # heap = []
        # result = {}
        # for interval in intervals:

        #     id_, start, end = interval[0], interval[1], interval[2]

        #     while heap and heap[0] <= start:
        #         _, room = heapq.heappop(heap)
        #         heapq.heappush(free_room, room)

        #     if free_room:
        #         room = heapq.heappop(free_room)
        #         heapq.heappush(heap, (end,room))
        #     else:
        #         room= len(heap)
        #         heapq.heappush(heap, (end,room))

        #     result[id_] = room
        # return result



        intervals.sort()
        result = 0
        busy = []
        for start, end in intervals:
            while busy and busy[0] <= start:
                heapq.heappop(busy)

            heapq.heappush(busy, end)
            result = max(result, len(busy))
        return result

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
        # events = []
        # for interval in intervals:
        #     start, end = interval[0], interval[1]

        #     events.append((start,1))
        #     events.append((end, -1))

        # events.sort()
        # rooms = 0
        # result = 0
        # for event in events:
        #     rooms += event[1]
        #     result = max(result, rooms)
        # return result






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


       # intervals.sort(key = lambda x:x[1]). if  x looks like [id, start, end]. I want to sort by start time

            



















        
        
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


        '''
        logger rate limitter

        last 10 sec

     3-yiou......12-hi. 10-hi

    (i-0)



  deque  (timestamp, message)


    message  -> timestamp dict


        shoulePrintmesage:
        if timestamp < deque[-1][1]:
            return false
            add to  deque
            remove timestamp - 10 log with popleft
            remove from message -> timestap
            
            check if new_message in dict, if yes  update dict to latest time stamp return False
            if not in dict add message -> timestamp and return True
        




    

        '''
