class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        '''
        heap bfs
        min_cost = grd[]

        bfs

        return grid[n-1][n-1]
        '''
        n = len(grid)
        min_cost = [[float("inf")]*n for _ in range(n)]
        min_cost[0][0] = grid[0][0]
        neighbors = [(1,0),(0,1),(-1,0),(0,-1)]
        heap = [(grid[0][0],0,0)]

        while heap:

            time, x, y = heapq.heappop(heap)

            if x == n-1 and y == n-1:
                return time

            if min_cost[x][y] < time:
                continue

            for dx, dy in neighbors:
                nx, ny = x+dx, y+dy
                if 0 <= nx < n and 0 <= ny < n and  min_cost[nx][ny] > max(time, grid[nx][ny]):
                    min_cost[nx][ny] = max(time, grid[nx][ny])
                    heapq.heappush(heap, (min_cost[nx][ny], nx, ny))

        return -1




        # '''
        # bfs

        # start = (0,0,0)
        # t = 0
        # heap = [start]
        # directions = [[0,1], [1,0], [0,-1], [-1,0]]

        # min_time = [[float("inf")]* len(grid[0]) for _ in range(len(grid)] #
        # while heap:
        #     time, x, y  = heap.heappop()
        #     if time > min_time[x][y]:
        #         continue
        #     for dx, dy in directions():
        #         nei_x, nei_y = x+dx, y+dy
        #         if time < grid[nei_x][nei_y]:
        #             new_time = grid[nei_x][nei_y]
        #         else:
        #             new_time = time
        #         if new_time < min_time[nei_x][nei_y]:
        #             min_time[nei_x][nei_y] = new_time
        #             heapq.heappush(new_time, nei_x, nei_y)
        # result = max(grid)
        # retuen result if result != float("inf") else -1
                    
        # '''
        # min_time = [[float("inf")]* len(grid[0]) for _ in range(len(grid))] 
        # start = (grid[0][0],0,0)
        # min_time[0][0] = grid[0][0]
        # t = 0
        # heap = [start] #
        # directions = [[0,1], [1,0], [0,-1], [-1,0]]
        # result = float("-inf")
        # while heap: #
        #     time, x, y  = heapq.heappop(heap) # (1,0,1) (24, 1,0)
        #     if x == len(grid)-1 and y == len(grid[0])-1:
        #         return time
        #     if time > min_time[x][y]:
        #         continue
        #     for dx, dy in directions: # 0,1 1,0
        #         nei_x, nei_y = x+dx, y+dy # 

        #         if -1< nei_x < len(grid) and -1 < nei_y < len(grid[0]):
                     
        #             new_time = max(grid[nei_x][nei_y],time) # 
        #             if new_time < min_time[nei_x][nei_y]:
        #                 min_time[nei_x][nei_y] = new_time
        #                 heapq.heappush(heap,(new_time, nei_x, nei_y))
        # return -1

        # # TC O(N) + E(logN)
        # #SC O(N+E)
        
        