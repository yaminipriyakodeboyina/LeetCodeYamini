class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:

#         dist = [float("inf")]*n

#         dist[src] = 0

#         for _ in range(k+1):
#             tmp = dist.copy()

#             for frm, to, price in flights:
#                 if dist[frm] == float("inf"):
#                     continue

#                 new_cost = dist[frm] + price

#                 if new_cost < dist[to]:
#                     tmp[to] = new_cost

#             dist = tmp

#         return -1 if dist[dst] == float("inf") else dist[dst]



        # '''
        # start with deque

        # while queu and level < k+1
        # pop and check if less than dist or continue
        # find nei
        # caldict
        # update if better
        # add to queue
        # level+!
        # # '''


        # dist = [float("inf")]*n

        # dist[src] = 0

        # for i in range(k+1):
        #     tmp = dist.copy()
        #     for frm, to, cost in flights:
        #         if dist[frm] == float("inf"):
        #             continue
                
        #         new_cost = dist[frm] + cost
        #         tmp[to] = min(tmp[to], new_cost)
        #     dist = tmp
        # return dist[dst] if dist[dst] != float("inf") else -1

        '''
        k+1


        '''
        INF = float("inf")
        dist = [INF] * n
        dist[src] = 0

        for i in range(k+1):
            tmp = dist.copy()

            for u, v, price in flights:

                if dist[u] == INF:
                    continue

                new_cost = dist[u] + price

                if tmp[v] > new_cost:
                    tmp[v] = new_cost
            dist = tmp
        return dist[dst] if dist[dst] != INF else -1







        

