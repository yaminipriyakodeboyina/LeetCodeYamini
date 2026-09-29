class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:


        '''
        intervals
        [)

        meeting will be delayed untill a room becomes free

        sort inetrvals with start time

        heap = [0-n-1]
        heapify
        dict [root]= frer
        iterate over the intervals

            while heap and heap[0[0] <= start:
                heappop()
                add  room free room heap
            
            if free:
                take a room a
                add to heap (end, room)
            else:
                heap pop
                heap push(end-start+end, room)
            
            add to heap invrese freq
            sae max used
        '''

        max_freq = 0
        result = None
        freq = defaultdict(int)
        intervals = meetings
        intervals.sort()
        free = [i for i in range(n)]
        heapq.heapify(free)
        busy = []
        
        for interval in intervals:
            while busy and busy[0][0] <= interval[0]:
                _, room = heapq.heappop(busy)
                heapq.heappush(free, room)
            free_room = None
            if free:
                free_room = heapq.heappop(free)
                heapq.heappush(busy,(interval[1],free_room))
            else:
                end, free_room = heapq.heappop(busy)
                wait = end - interval[0]
                heapq.heappush(busy,(wait+interval[1],free_room))
            
            freq[free_room] += 1
            if max_freq <  freq[free_room] or(max_freq == freq[free_room] and free_room < result) :
                result = free_room
                max_freq = freq[free_room]
        return result
            
            






















        # meetings.sort()

        # free = list(range(n))
        # heapify(free)

        # busy = []  # (end_time, room)
        # count = [0] * n

        # for start, end in meetings:
        #     duration = end - start

        #     # Free all rooms whose meeting ended before this meeting starts
        #     while busy and busy[0][0] <= start:
        #         _, room = heappop(busy)
        #         heappush(free, room)

        #     if free:
        #         room = heappop(free)
        #         actual_end = end
        #     else:
        #         earliest_end, room = heappop(busy)
        #         actual_end = earliest_end + duration

        #     count[room] += 1
        #     heappush(busy, (actual_end, room))

        # return count.index(max(count))