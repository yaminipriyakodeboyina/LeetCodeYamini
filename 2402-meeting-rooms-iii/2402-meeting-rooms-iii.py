import heapq
class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:


        '''
        [a,b)

        intervals. sort()

        heapify 0- n-1

        iterate over the them

            while heap and end <= strat
                pop the completed meeting from geap
                add to free room to free_room heap
            if free rooms are available
                heap op frm free rooms and assign to new ,eeting and add to busy ehap
            else:
                pop from busy heap
                assign that root the current meeting with end+duration

            we check max_room assigned with present room , if tie use the smaller roo mo
        return room

        '''

        free_room = [i for i in range(n)]

        heapq.heapify(free_room)

        busy_room = []

        freq = defaultdict(int)
        max_freq = (0,None)
        intervals = meetings
        intervals.sort()

        for interval in intervals:

            start, end = interval[0], interval[1]

            while busy_room and busy_room[0][0] <= start:
                _, room = heapq.heappop(busy_room)
                heapq.heappush(free_room, room)
            
            curr_room =  None  
            if free_room:
                curr_room = heapq.heappop(free_room)
            else:
                early_end, curr_room = heapq.heappop(busy_room)
                end = early_end+(end-start)
            heapq.heappush(busy_room, (end, curr_room))

            freq[curr_room] += 1

            if max_freq[0] < freq[curr_room] or (max_freq[0] == freq[curr_room] and max_freq[1] > curr_room):
                max_freq = (freq[curr_room], curr_room)

        return max_freq[1]













        # '''
        # intervals
        # [)


        # return 
        #     max room used
        #     lesser index

        # meeting will be delayed untill a room becomes free

        # sort inetrvals with start time

        # heap = [0-n-1]
        # heapify
        # dict [root]= frer
        # iterate over the intervals

        #     while heap and heap[0[0] <= start:
        #         heappop()
        #         add  room free room heap
            
        #     if free:
        #         take a room a
        #         add to heap (end, room)
        #     else:
        #         heap pop
        #         heap push(end-start+end, room)
            
        #     add to heap invrese freq
        #     sae max used
        # '''

        # max_freq = 0
        # result = None
        # freq = defaultdict(int)
        # intervals = meetings
        # intervals.sort()
        # free = [i for i in range(n)]
        # heapq.heapify(free)
        # busy = []
        
        # for interval in intervals:
        #     while busy and busy[0][0] <= interval[0]:
        #         _, room = heapq.heappop(busy)
        #         heapq.heappush(free, room)
        #     free_room = None
        #     if free:
        #         free_room = heapq.heappop(free)
        #         heapq.heappush(busy,(interval[1],free_room))
        #     else:
        #         end, free_room = heapq.heappop(busy)
        #         wait = end - interval[0]
        #         heapq.heappush(busy,(wait+interval[1],free_room))
            
        #     freq[free_room] += 1
        #     if max_freq <  freq[free_room] or(max_freq == freq[free_room] and free_room < result) :
        #         result = free_room
        #         max_freq = freq[free_room]
        # return result
            
            






















        # # meetings.sort()

        # # free = list(range(n))
        # # heapify(free)

        # # busy = []  # (end_time, room)
        # # count = [0] * n

        # # for start, end in meetings:
        # #     duration = end - start

        # #     # Free all rooms whose meeting ended before this meeting starts
        # #     while busy and busy[0][0] <= start:
        # #         _, room = heappop(busy)
        # #         heappush(free, room)

        # #     if free:
        # #         room = heappop(free)
        # #         actual_end = end
        # #     else:
        # #         earliest_end, room = heappop(busy)
        # #         actual_end = earliest_end + duration

        # #     count[room] += 1
        # #     heappush(busy, (actual_end, room))

        # # return count.index(max(count))