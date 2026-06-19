class Solution:
    def numBusesToDestination(self, routes: List[List[int]], source: int, target: int) -> int:

        '''
        B0[1 -> 5 -> 7]
        1, 5, 7 nodes
        bus route is edge
        src target
        0 [1,5,7], 1[2,5,6] 3[6,8,7], [7,10,11]
        5, 9
        B0 1,5,7, -> 1,7,2,6 -> 2,5,8,9

        5, [1,7,2,6] -> [2,5,8,9]
        keep visited

        return node

        5 = B1[6,7]b2[8,9]
        '''
        if source == target:
            return 0

        adjList = defaultdict(list)

        # stop -> list of bus routes that include this stop
        for r in range(len(routes)):
            for stop in routes[r]:
                adjList[stop].append(r)

        if source not in adjList or target not in adjList:
            return -1

        q = deque()
        visited_routes = set()

        # Add all routes that contain source
        for route in adjList[source]:
            q.append(route)
            visited_routes.add(route)

        busCount = 1

        while q:
            size = len(q)

            for _ in range(size):
                route = q.popleft()

                # Check every stop in this bus route
                for stop in routes[route]:
                    if stop == target:
                        return busCount

                    # From this stop, try all other bus routes
                    for nextRoute in adjList[stop]:
                        if nextRoute not in visited_routes:
                            visited_routes.add(nextRoute)
                            q.append(nextRoute)

            busCount += 1

        return -1