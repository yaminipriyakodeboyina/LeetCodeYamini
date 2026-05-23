class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        '''
        bfs 

        start - 0,0
        end - n-1, n-1

        empty grid -> -1

        start with 0,0
        bfs
        store visited
        reach n-1, n-1 return level
        return -1



        start = [0,0]
        n = len(grid)
        queue = deque([start])
        grid[0][0] = 1
        level = 1
        directions = [[1,0],[0,1],[-1,0],[0,-1],[-1,-1],[1,-1],[-1,1],[1,1]]
        while queue:
            for _ in range(len(queue)):
                x, y = queue.popleft()
                for dx, dy in directions:
                    nx, ny = x+dx, y+dy
                    if nx == n-1 and ny == n-1:
                        return level+1
                    if grid[nx][ny] == 0:
                        grid[nx][ny] = 1
                        queue.append([nx,ny])
            level += 1
        return -1


        '''

        # [[0,0,0],[1,1,0],[1,1,0]]
        n = len(grid)
        if grid[0][0] == 1 or grid[n-1][n-1] == 1:
            return -1
        start = [0,0]
       
        queue = deque([start])
        grid[0][0] = 1
        level = 1
        directions = [[1,0],[0,1],[-1,0],[0,-1],[-1,-1],[1,-1],[-1,1],[1,1]]
        while queue:
            for _ in range(len(queue)):
                x, y = queue.popleft()
                if x == n-1 and y == n-1:
                    return level
                for dx, dy in directions:
                    nx, ny = x+dx, y+dy # 2,2
                    if -1 < nx < n and -1 < ny < n and grid[nx][ny] == 0:
                        grid[nx][ny] = 1
                        queue.append([nx,ny])
            level += 1
        return -1
        