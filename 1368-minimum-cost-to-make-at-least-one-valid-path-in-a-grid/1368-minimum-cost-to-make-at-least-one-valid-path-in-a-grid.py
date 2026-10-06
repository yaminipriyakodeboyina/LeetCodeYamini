class Solution:
    def minCost(self, grid: List[List[int]]) -> int:
        '''
        paths,
        0,0
        m-1,n-1


        # '''
        # def valid(nr, nc):
        #     return 0<=nr<num_rows and 0<=nc<num_cols
        # directions = [(0,1),(0,-1),(1,0),(-1,0)]
        # num_rows, num_cols = len(grid), len(grid[0])
        # min_cost = [[float("inf")] * num_cols for _ in range(num_rows)]
        # min_cost[0][0] = 0
        # queue = deque([(0,0,0)])


        # while queue:
        #     r, c, cost = queue.popleft()

        #     for index, (dx,dy) in enumerate(directions):
        #         nr, nc = r+dx, c+dy

        #         n_cost = 0 if grid[r][c] == index+1 else 1

        #         if (valid(nr, nc) and cost + n_cost < min_cost[nr][nc]):
        #             min_cost[nr][nc] = cost +n_cost
        #             if grid[r][c] == index+1:
        #                 queue.appendleft((nr,nc,cost + n_cost))
        #             else:
        #                 queue.append((nr,nc,cost + n_cost))
        # return min_cost[num_rows-1][num_cols-1]

        rows = len(grid)
        cols = len(grid[0])

        if rows == 0 or cols == 0:
            return 0

        def valid(r,c):
            if 0 <= r < rows and 0<= c< cols:
                return True
            return False

        min_cost = [[float("inf")]*cols for _ in range(rows)]

        start = (0,0,0)
        min_cost[0][0] = 0
        directions = [(0,1),(0,-1),(1,0),(-1,0)]
        queue = deque([start])

        while queue:

            cost, r, c = queue.popleft()

            if r == rows - 1 and c == cols -1:
                return cost 

            for index, (dr, dc) in enumerate(directions):

                nr = r+dr
                nc = c+dc

                if not valid(nr, nc):
                    continue

                added_cost = 0 if grid[r][c] == index+1 else 1

                new_cost = cost + added_cost

                if new_cost < min_cost[nr][nc]:
                    min_cost[nr][nc] = new_cost

                    if added_cost == 0:
                        queue.appendleft((new_cost, nr, nc))

                    else:
                        queue.append((new_cost, nr, nc))

        return -1



                



        

        
        '''
        state (x,y,cost)

        start (0,0,0)

        add that to queue
        best[(0,0)] = 0

        while queue:
            x,y,cost = popleft from queue
            if cost != best[(x,y)]:
                continue
            if x,y == final state:
                return cost

            for dr,dy in direction
                cal nr, nc
                # don't chage sign
                new_cost = cost
                new_cost < best[nx,nc]:
                    best[nx,nc] = new_cost
                    append(nr,nc,new_cost)

                # change sign
                new_cost = cost+1
                new_cost < best[nx,nc]:
                    best[nx,nc] = new_cost
                    append(nr,nc,new_cost)



        '''

        '''
        calculate the edges

        best[(x,y)] = cost
        start(cost, x,y)
        add to the queue

        while queue:
            popleft
            skip if cost stale 
            x, y = dest resturn the cost:

            iterate through neighbours:
                edge_cost = 0 gris[r][c] == direction else 1:

                new_cost = cost+edgecost
                if new_cost < best of beighbours
                    if edgecost == 1:
                        queue.append(cost,x,y)
                    elsE:
                        queue.appendleft(cost,x,y)


        '''