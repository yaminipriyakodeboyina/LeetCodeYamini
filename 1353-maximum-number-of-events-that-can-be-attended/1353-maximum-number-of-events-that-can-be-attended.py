class Solution:
    def maxEvents(self, events: List[List[int]]) -> int:


        '''
        events = [start, end]

        [a1, b1], 
            [a2, b2]
                a3
        max non overlapping ranges

        sort with end

        [a1,a2]

        '''


        minheap = []

        day = 0

        events.sort()
        index = 0
        n = len(events)
        result = 0
        while minheap or index < n:

            # skip the days if there are no events
            if not minheap:
                day  = max(events[index][0], day)

            # remove completed events
            while minheap and minheap[0] < day:
                heapq.heappop(minheap)

            #add events which are alraedy started
            while index < n and events[index][0] <= day:
                heapq.heappush(minheap, events[index][1])
                index += 1

            # attend events with early end time

            if minheap:
                heapq.heappop(minheap)
                day+=1
                result += 1
        return result

            


       
       
       
       
       
       
       
       
       
       
       
       
       
     