class Solution:
    def minimumCost(self, n: int, highways: List[List[int]], discounts: int) -> int:


        '''
        n cities

        0 to n-1


        [city1, city2, toll]

        bidirectional

        disacount  -> toll//2
        used one and once per highway
        min total cost 0 -> n-1
        -1 if not possible

        3 - > 2

        state -> (cost, node, discount_remaining)
        best_cost(node, discount_remaining)
        iterat ethrough highs
            buikd edge[u].appen(v,toll)
            edge[v].append(u, toll)

        heap = (0, 0, discounts)

        while heap:
            cost, node, dest = heappop the node

            if cost is oudated :
                continue
            node == dest:
            retun cost

            explore neighbors v, toll
                discount 

                new cost = cost + toll//2
                if new < bestcost[(v, discount-1)]:
                    update the dict
                
                    append to the queue
                without discout



        return -1


        tc (e*d)log(n*d) + O(e)

        sc = O(n*d)+e


        '''
        edges = defaultdict(list)
        for u, v, toll in highways:
            edges[u].append((v,toll))
            edges[v].append((u,toll))


        best_cost = {}

        start = (0, discounts,0)

        heap = []

        heapq.heappush(heap, start)
        best_cost[(discounts,0)] = 0


        while heap:

            cost, discount_remaining , node = heapq.heappop(heap)

            if cost != best_cost[(discount_remaining, node)]:
                continue

            if node == n-1:
                return cost

            
            for nei_node, toll in edges[node]:

                # with discount
                if discount_remaining > 0:
                    new_cost = cost+(toll//2)
                    if new_cost < best_cost.get((discount_remaining-1,nei_node), float("inf")):
                        best_cost[(discount_remaining-1,nei_node)] = new_cost
                        heapq.heappush(heap,(new_cost, discount_remaining-1, nei_node))

                
                # without discount
                new_cost = cost+toll
                if new_cost < best_cost.get((discount_remaining,nei_node), float("inf")):
                    best_cost[(discount_remaining,nei_node)] = new_cost
                    heapq.heappush(heap, (new_cost, discount_remaining, nei_node))
        return -1

























        
        # '''
        # (cost, discount, city)
        # start (0, discounts, 0)
        # add start to heap
        # min_cost[discount][city]
        # while heap
        # heappop
        # check if cost is less than min_cost dic, if not contnue
        
        # explore neibours
        # cal min_cost with and withiut discount, decrement discount for taken case
        # if both are less than min_cost[discount][nie_city]
        # add to queue
        # update min_cost

        # return min_cost[0][city] if not inf else -1

        # '''

        # # time : O(E log V)
        # # space E+v

        # # e - highways*discount
        # # v- cities * discounts
        

        # '''
        # cost, node, discounts
        # '''
