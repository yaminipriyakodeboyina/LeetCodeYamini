class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:

        '''
        edges with weights
        Dijiktra's algo

        return max of time take by all nodes
        '''
        edges = defaultdict(list)
        for u ,v, t in times:
            edges[u].append((v,t))

        heap = [(0,k)]
        node_time = [float("inf")]*(n+1)
        node_time[k] = 0

        while heap:

            time, node = heapq.heappop(heap)

            for nei_node, nei_time in edges[node]:

                time_taken = time + nei_time

                if time_taken < node_time[nei_node]:
                    heapq.heappush(heap, (time_taken, nei_node))
                    node_time[nei_node] = time_taken
        max_time = max(node_time[1:])
        return max_time if max_time != float("inf") else -1




        