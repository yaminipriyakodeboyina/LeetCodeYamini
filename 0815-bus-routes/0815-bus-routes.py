class Solution:
    def numBusesToDestination(self, routes: List[List[int]], source: int, target: int) -> int:




        '''
        [1,2,7], [3,4,7]

        min buses

        start < bus with bustop


        bus_stop -> buses set

        bus -> bustop

        bus -> edge buses

        iterate through each bus:
            for every busstip in bus
                    edge[cuur_buss].append( buses set)

        start

        add buses in queue

        while queu
            pop

            target in th bus -> bustops

            for stop -> edge buses:

                    for bus in busses:
                        
        '''



        # bus_stop -> [buses]

        if source == target:
            return 0
        
        stop_buses = defaultdict(list)
        
        for route in range(len(routes)):
            for stop in routes[route]:
                stop_buses[stop].append(route)

        
        visited = set()

        queue = deque()

        for route in stop_buses[source]:
            visited.add(route)
            queue.append(route)

        buses = 1

        while queue:

            for _ in range(len(queue)):

                route = queue.popleft()

                for stop in routes[route]:
                    if stop == target:
                        return buses

                    for nei_bus in stop_buses[stop]:
                        if nei_bus not in visited:
                            visited.add(nei_bus)
                            queue.append(nei_bus)
            buses+=1
        return -1


        
        





        # '''
        # bustopes Node 

        # buses is edges

        # 1->2
        # 2->7
        # 3->6
        # 6->7

        # 7->1,3


        # ietrate over the i:
        #     i -> set(bustops)


        # iterate over the i:
        #     ieterate over i,j:
        #         i!=j:
        #         for bus in set(i):
        #             if bus in setof j
        #         edge[i].append[j]        
        #         edge[j].append(i)

        # for i in 
        #     if src in set
        #     add to queue
        #     visisted
        # level1
        
        # while queue:

        # '''

























        # '''
        # [1,2,3], [1]
        # src target

        # noDES = buses

        # EDGES - 

        # 0 -> 1. bus

        # src = bused which can start at 1

        # dest = route that has 6 in route

        # edge 

        # i -> 

        # O(rotes) + o(ROUTES^2)


        # bus stops 

        # edges buses

        # start src

        # edges

        # 1,2,7

        # 1.2
        # 2->7
        # 7->1

        # start in queue
        # visited
        # level = 0
        # while queu
        #     for _range

        # O(n) + 


    

        # '''

        # # edges = defaultdict(list)
        # # for i in range(len(routes)):
        # #     for bus in routes[i]
        # #         edges[bus].append(i)


        # # for i in range(len(routes)):
        # #     for bus in routes[i]:
        # #         for 
        # #     graph[i].append()


        # # for edge 













        # # '''
        # # B0[1 -> 5 -> 7]
        # # 1, 5, 7 nodes
        # # bus route is edge
        # # src target
        # # R0 [1,5,7], R1[2,5,6] R3[6,8,7], 
        # # 5 - R0, R1
        # # 1, R0
        # # 7 - R0, R3
        # # 2 - R1
        # # 6 - R1, R3

        # # R0, R1 [1,5,7,2,6]




        # # B0 1,5,7, -> 1,7,2,6 -> 2,5,8,9

        # # 5, [1,7,2,6] -> [2,5,8,9]
        # # keep visited

        # # return node

        # # 5 = B1[6,7]b2[8,9]



        # # '''
        # # if source == target:
        # #     return 0

        # # adjList = defaultdict(list)

        # # # stop -> list of bus routes that include this stop
        # # for r in range(len(routes)):
        # #     for stop in routes[r]:
        # #         adjList[stop].append(r)

        # # if source not in adjList or target not in adjList:
        # #     return -1

        # # q = deque()
        # # visited_routes = set()

        # # # Add all routes that contain source
        # # for route in adjList[source]:
        # #     q.append(route)
        # #     visited_routes.add(route)

        # # busCount = 1

        # # while q:
        # #     size = len(q)

        # #     for _ in range(size):
        # #         route = q.popleft()

        # #         # Check every stop in this bus route
        # #         for stop in routes[route]:
        # #             if stop == target:
        # #                 return busCount

        # #             # From this stop, try all other bus routes
        # #             for nextRoute in adjList[stop]:
        # #                 if nextRoute not in visited_routes:
        # #                     visited_routes.add(nextRoute)
        # #                     q.append(nextRoute)

        # #     busCount += 1

        # # return -1