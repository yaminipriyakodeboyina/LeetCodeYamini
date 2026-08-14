class Solution:
    def minimumObstacles(self, grid: List[List[int]]) -> int:


        '''
        0-1

        start = (0,0)
        state cost,x,y
        neigh up,down, left, right

        best[start] = 0
        add start to queue

        while queue:
            cost, cell = popleft
            if cost is ste:
                continue
            if cell == dest:
                return cost
            iterate over the neigbours/
                edge_cost = obstae is 1 or 0
                new_cost = cost_edge_cost
                don't consider add if new_cost
                update the best_cost
                add to queue in the front if edge_cost=0 else add to queue end
        return -1
        '''
        m = len(grid)
        n = len(grid[0])
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        start = (0,0)

        best = dict()
        
        best[start] = 0
        #(cost, r,c)
        queue = deque([(0,0,0)])

        while queue:

            cost, row, col = queue.popleft()

            if cost != best.get((row,col), float("inf")):
                continue
            
            if row == m-1 and col == n-1:
                return cost

            for dr, dc in directions:
                nr, nc = row + dr, col + dc

                if not (0 <= nr < m and 0 <= nc < n):
                    continue
                
                edge_cost = grid[nr][nc]

                new_cost = cost + edge_cost

                if new_cost < best.get((nr,nc), float("inf")):
                    best[(nr,nc)] = new_cost

                    if edge_cost == 0:
                        queue.appendleft((new_cost, nr, nc))
                    else:
                        queue.append((new_cost, nr, nc))
        return -1


        '''
        0   1
        0   1

        result - 0. dst(1,1). 

        cost    row,col    queue                   best                 edge_cost           (nr,nc)             new_cost

                            (0,1,1)                (0,0): 0
        0       0,0          (0,1,0)               (1,0):0                  0                  (1,0)              0
                              (1,0,1)               (0,1):1                 1                  (0,1)              1

        0       1,0           ()                      (1,1):0               0                   (1,1)             0     
        0       1,1  
        



        

        

        '''

                
                    





        # rows = len(grid)
        # cols = len(grid[0])
        # directions = [(0,1),(1,0),(0,-1),(-1,0)]
        # queue = deque([(0,0,0)])

        # min_cost = [[float("inf")] * cols for _ in range(rows)]
        # min_cost[0][0] = 0
        # while queue:

        #     r, c, cost = queue.popleft()

        #     for dx, dy in directions:
        #         nr, nc = r+dx, c+dy
               
        #         if 0 > nr or nr >= rows or 0 > nc or nc >= cols:
        #             continue

        #         n_cost = 1 if grid[nr][nc] == 1 else 0

        #         if cost+ n_cost >= min_cost[nr][nc]:
        #             continue
        #         min_cost[nr][nc] = cost+n_cost
        #         if grid[nr][nc] == 1:
        #             queue.append((nr,nc,cost+n_cost))
        #         else:
        #             queue.appendleft((nr,nc,cost+n_cost))
        # return min_cost[rows-1][cols-1]

        