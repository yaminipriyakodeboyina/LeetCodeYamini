class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        

        
        freq = Counter(tasks)


        available = []
        result = []
        for task in freq:    
            heapq.heappush(available, (-freq[task], task))
        

        heapq.heapify(available)

        cooldown = deque()

        time = 0
        while available or cooldown:

            while cooldown and cooldown[0][0] <= time:
                _, remaining, task = cooldown.popleft()
                heapq.heappush(available, (remaining, task))
            
            if available:
                remaining, task = heapq.heappop(available)

                remaining += 1
                result.append(task)

                if remaining < 0:
                    cooldown.append((time+n+1, remaining, task))
            else:
                result.append("_")
            
            time+=1
        return time


        