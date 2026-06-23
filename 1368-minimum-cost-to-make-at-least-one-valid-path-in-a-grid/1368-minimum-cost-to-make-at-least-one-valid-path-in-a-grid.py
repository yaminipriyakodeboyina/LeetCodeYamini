class Solution:
    def minCost(self, grid: List[List[int]]) -> int:
        '''
        paths,
        0,0
        m-1,n-1


        '''
        def valid(nr, nc):
            return 0<=nr<num_rows and 0<=nc<num_cols
        directions = [(0,1),(0,-1),(1,0),(-1,0)]
        num_rows, num_cols = len(grid), len(grid[0])
        min_cost = [[float("inf")] * num_cols for _ in range(num_rows)]
        min_cost[0][0] = 0
        queue = deque([(0,0,0)])


        while queue:
            r, c, cost = queue.popleft()

            for index, (dx,dy) in enumerate(directions):
                nr, nc = r+dx, c+dy

                n_cost = 0 if grid[r][c] == index+1 else 1

                if (valid(nr, nc) and cost + n_cost < min_cost[nr][nc]):
                    min_cost[nr][nc] = cost +n_cost
                    if grid[r][c] == index+1:
                        queue.appendleft((nr,nc,cost + n_cost))
                    else:
                        queue.append((nr,nc,cost + n_cost))
        return min_cost[num_rows-1][num_cols-1]

        
        