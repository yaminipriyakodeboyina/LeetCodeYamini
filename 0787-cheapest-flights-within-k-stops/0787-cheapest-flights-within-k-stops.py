class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
       
        edges = defaultdict(list)

        for s, d, p in flights:
            edges[s].append((d,p))
        
        queue = deque([(0,src)])
        min_cost = [float("inf")]* n
        min_cost[src] = 0
        stops = 0
        while queue and stops <= k:
            
            for _ in range(len(queue)):
                price, node = queue.popleft()

                for d, p in edges[node]:
                    if price+p < min_cost[d]:
                        queue.append((price+p, d))
                        min_cost[d] = price+p
            stops+=1

        return min_cost[dst] if min_cost[dst] != float("inf") else -1
