class Solution:
    def minimumObstacles(self, grid: List[List[int]]) -> int:

        rows = len(grid)
        cols = len(grid[0])
        directions = [(0,1),(1,0),(0,-1),(-1,0)]
        queue = deque([(0,0,0)])

        min_cost = [[float("inf")] * cols for _ in range(rows)]
        min_cost[0][0] = 0
        while queue:

            r, c, cost = queue.popleft()

            for dx, dy in directions:
                nr, nc = r+dx, c+dy
               
                if 0 > nr or nr >= rows or 0 > nc or nc >= cols:
                    continue

                n_cost = 1 if grid[nr][nc] == 1 else 0

                if cost+ n_cost >= min_cost[nr][nc]:
                    continue
                min_cost[nr][nc] = cost+n_cost
                if grid[nr][nc] == 1:
                    queue.append((nr,nc,cost+n_cost))
                else:
                    queue.appendleft((nr,nc,cost+n_cost))
        return min_cost[rows-1][cols-1]

        