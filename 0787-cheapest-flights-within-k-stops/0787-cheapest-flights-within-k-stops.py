class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:


        # '''

        # from, to, price

        # atmost k stops
        # k+1 edges

        # belmanford's algorithm


        # assign price taken to reach nodes inf

        # start = 0

        # iterate over k-1 nodes
        #     iterate over the edges:
        #     from is not inf
        #         cal to = from +price
        #         update the array

        #     assign new array to old for next iteration

        #     Time complexity O(ke)
        #     space complexity O(n)
        # '''

        
        
        # min_price = [float("inf")]*n
        # min_price[src] = 0
        # parent = {}
        # parent[src] = -1
        # for i in range(k+1):
        #     temp = min_price.copy()
        #     for from_, to_ , price in flights:

        #         if min_price[from_] == float("inf"):
        #             continue
                
        #         to_price = min_price[from_]+ price

        #         if to_price < temp[to_]:
        #             temp[to_] = to_price
        #             parent[to_] = from_
        #     min_price = temp

        # route = []

        # city = dst

        # while city != -1:
        #     route.append(city)
        #     city = parent[city]
        
        # route.reverse()
        # print(route)

        # return min_price[dst] if min_price[dst] != float("inf") else -1

            




        # INF = float("inf")
        # dist = [INF] * n
        # dist[src] = 0

        # for i in range(k+1):
        #     tmp = dist.copy()

        #     for u, v, price in flights:

        #         if dist[u] == INF:
        #             continue

        #         new_cost = dist[u] + price

        #         if tmp[v] > new_cost:
        #             tmp[v] = new_cost
        #     dist = tmp
        # return dist[dst] if dist[dst] != INF else -1




        # max_edges = k+1

        # dp = [[float("inf")]*n for _ in range(max_edges+1)]

        # parent = [[-1]*n for _ in range(max_edges+1)]

        # dp[0][src] = 0

        # for edge_used in range(1, max_edges+1)

        #     for from_, to_, price in flights:

        #         previous_cost = previous[edge_used-1][from_]

        #         if previous_cost == float("inf"):
        #             continue

        #         candidate = previous_cost + price

        #         if candidate < dp[edges_used][to_]:
        #             dp[edges_used][to_]= candidate
        #             parent[edges_used][to_]=from_

        # best_edge = None
        # best = float("inf")
        # for i in range(max_edges+1):
        #     if best > dp[i][dst]:
        #         best = dp[i][dst]
        #         best_edge = i

        # if best == float("inf"):
        #     return -1, []

        # route = [dst]
        # city = dst
        # edges_used = best_edges



        '''

        n cities
        flights - frm, to ,prices
        src, dst, k
        atmost k stops
        
        restuurn cheespest price from src to dest using kstops
            return -1 if no such route

        Bellman fords

        k stops - k+1 edges
        dist = [inf]*n
        min_dist[src] = 0
        iterate k+1 edges:
            tmp = dist.copy()
            iterave each edge (u,v, w)
                if u is inf:
                    continue
                
                cost_v = dist[u] + weight

                if cost_v < tmp[v]:
                    tmp[v]
            dist = tmp

        retun dist[dst] if not inf or -1
        O(ne)
        space o(N)



        '''

        best_cost = [float("inf")]*n

        best_cost[src] = 0

        for _ in range(k+1):
            tmp = best_cost.copy()
            for u, v, w in flights:
                
                if best_cost[u] == float("inf"):
                    continue

                new_cost = best_cost[u] + w

                if new_cost < tmp[v]:
                    tmp[v] = new_cost
            best_cost = tmp

        return best_cost[dst] if best_cost[dst] != float("inf") else -1




        









        

