class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        '''
        bfs

        start = (0,0,0)
        t = 0
        heap = [start]
        directions = [[0,1], [1,0], [0,-1], [-1,0]]

        min_time = [[float("inf")]* len(grid[0]) for _ in range(len(grid)] #
        while heap:
            time, x, y  = heap.heappop()
            if time > min_time[x][y]:
                continue
            for dx, dy in directions():
                nei_x, nei_y = x+dx, y+dy
                if time < grid[nei_x][nei_y]:
                    new_time = grid[nei_x][nei_y]
                else:
                    new_time = time
                if new_time < min_time[nei_x][nei_y]:
                    min_time[nei_x][nei_y] = new_time
                    heapq.heappush(new_time, nei_x, nei_y)
        result = max(grid)
        retuen result if result != float("inf") else -1
                    
        '''
        min_time = [[float("inf")]* len(grid[0]) for _ in range(len(grid))] 
        start = (grid[0][0],0,0)
        min_time[0][0] = grid[0][0]
        t = 0
        heap = [start] #
        directions = [[0,1], [1,0], [0,-1], [-1,0]]
        result = float("-inf")
        while heap: #
            time, x, y  = heapq.heappop(heap) # (1,0,1) (24, 1,0)
            if time > min_time[x][y]:
                continue
            for dx, dy in directions: # 0,1 1,0
                nei_x, nei_y = x+dx, y+dy # 

                if -1< nei_x < len(grid) and -1 < nei_y < len(grid[0]):
                    if  time < grid[nei_x][nei_y]: # 0 < 24
                        new_time = grid[nei_x][nei_y] # 1
                    else:
                        new_time = time # 
                    if new_time < min_time[nei_x][nei_y]:
                        min_time[nei_x][nei_y] = new_time
                        heapq.heappush(heap,(new_time, nei_x, nei_y))
        result = min_time[-1][-1]
        return result if result != float("inf") else -1
        
        