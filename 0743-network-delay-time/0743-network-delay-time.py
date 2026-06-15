class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:

        edges = defaultdict(list)
        
        for u, v, w in times:
            edges[u].append((v, w))

        min_times = [float("inf")]*(n+1)
        min_times[k] = 0

        heap = [(0,k)]

        while heap:

            time, node = heapq.heappop(heap)

            if time > min_times[node]:
                continue

            for next_node, next_time in edges[node]:
                if min_times[next_node] > time + next_time:
                    heapq.heappush(heap, (time+next_time, next_node))
                    min_times[next_node] = time+next_time
        result = max(min_times[1:])

        return result if result != float("inf") else -1





        # '''
        # edges
        # bfs
        # max_time
        # all nodes

        # edges = defaultdict(list)
        # for entry in times:
        #     edges[entry[0]].append([entry[1],entry[2]])

        # start = [k,0,{0}]
        # queue = deque([start])
        # min_time = [float("inf")]*n
        # min_time[k] = 0
        # result = float("inf")
        # while queue:
        #     curr_node, curr_time, curr_set = queue.popleft()
        #     if len(curr_set) = n:
        #         result = min(result, curr_time)
        #         continue
        #     for nei_node, nei_time in edges[curr_node]:
        #         new_time = curr_time + nei_time
        #         if new_time < min_time[nei_node]:
        #             min[nei_node] = new_time
        #             queue.append([nei_node, new_time])
        # return result if result != 


        # '''

        # edges = defaultdict(list) #
        # for entry in times:
        #     edges[entry[0]].append([entry[1],entry[2]]) # 2 -(1,1) 2-(3,1), 3-(4,1)


        # heap = [(0,k)]
        # min_time = [float("inf")] * (n+1)
        # min_time[k] = 0
        # result = float("inf")
        # while heap:
        #     curr_time, curr_node = heapq.heappop(heap) #(2,0,1)
        #     if curr_time > min_time[curr_node]:
        #         continue
        #     for nei_node, nei_time in edges[curr_node]:  #1,1
        #         new_time = curr_time + nei_time # 1
        #         if new_time < min_time[nei_node]:
        #             min_time[nei_node] = new_time # 1-1
        #             heapq.heappush(heap,(new_time,nei_node)) # 2, 1, 2
        # result = max(min_time[1:])
        # return result if result != float("inf") else -1
        