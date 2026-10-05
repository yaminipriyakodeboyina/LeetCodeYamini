class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        '''
        if cpu is idle , cpu will choose shortest processing time

        (processingTime, index)
        [1,5], [2,1][3,4],[4,1] 
         [10,3]   
        [4,3][1,4]
        order of processes

        heap 

        sort the tasks with [enquetime, processingTime]
        cpu = tasks[0]
        while true:

        use while loop to iterate over the inputs:
        cal current tak end
        and check if start time of next task < endtime:
            store it in heap(processing, index)
        else:
            complete process tasks till end time reaches next startime
        
        tasks exhausted

        pop and add to the result
        '''
        indexed = []

        for i, (enqueue, process) in enumerate(tasks):
            indexed.append((enqueue, process, i))

        indexed.sort()

        n = len(tasks)
        i = 0
        time = 0
        heap = []
        ans = []

        while i < n or heap:
            # If CPU is idle, jump to the next available task time
            if not heap and time < indexed[i][0]:
                time = indexed[i][0]

            # Add all tasks available at current time
            while i < n and indexed[i][0] <= time:
                enqueue, process, idx = indexed[i]
                heapq.heappush(heap, (process, idx))
                i += 1

            # Pick shortest processing time; tie by smallest index
            process, idx = heapq.heappop(heap)
            ans.append(idx)
            time += process

        return ans