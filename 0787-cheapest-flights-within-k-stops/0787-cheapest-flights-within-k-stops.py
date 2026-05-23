class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        '''
        since we need to find the cheapest pric with k stops
        BFS and level greater than k return without proceeding

        edge dict with cost

        for flight in flights:
            edge[flight[0]].append([flight[1],flight[2]])
        path = []
        start = (src, 0)

        queue = dequeu([start])
        visited = set()
        visited.add([(src,0)])
        level = 0
        result = float("inf")
        while queue:
            for _ in range(len(queue)):
                curr_node, cost = queue.popleft()
                if curr_node == dst:
                    result = min(result, cost)

                for nei, nei_cost in edge[curr_node]:
                    if (nei, nei_cost) not in visited:
                        queue.append((nei, cost + nei_cost))
                        visited.add((nei, nei_cost))
            level += 1
            if level > k:
                break
        return result
        
            


        '''
        edge = defaultdict(list)
        for flight in flights:
            edge[flight[0]].append([flight[1],flight[2]])
        

        start = [src, 0]
        queue = deque([start])
        level = 0
        result = float("inf")
        min_cost = [float("inf")] * n
        min_cost[src] = 0 
        while queue:
            for _ in range(len(queue)):
                curr_node, cost = queue.popleft()
                if curr_node == dst:
                    result = min(result, cost)
                    continue

                for nei, nei_cost in edge[curr_node]:
                    new_cost = cost + nei_cost
                    if min_cost[nei] > new_cost:
                        queue.append((nei, new_cost))
                        min_cost[nei] = new_cost
            level += 1
            if level-1 > k:
                break
        return result if result != float("inf") else -1
        