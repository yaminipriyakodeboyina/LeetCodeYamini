class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:


        '''

        from, to, price

        atmost k stops
        k+1 edges

        belmanford's algorithm


        assign price taken to reach nodes inf

        start = 0

        iterate over k-1 nodes
            iterate over the edges:
            from is not inf
                cal to = from +price
                update the array

            assign new array to old for next iteration

            Time complexity O(ke)
            space complexity O(n)
        '''

        
        
        min_price = [float("inf")]*n
        min_price[src] = 0
        for i in range(k+1):
            temp = min_price.copy()
            for from_, to_ , price in flights:

                if min_price[from_] == float("inf"):
                    continue
                
                to_price = min_price[from_]+ price

                if to_price < temp[to_]:
                    temp[to_] = to_price
            min_price = temp

        return min_price[dst] if min_price[dst] != float("inf") else -1

            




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







        

