class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        

        '''
        
        time complexity O(nm)
        space complexity O(mn)
        '''

        def valid(r,c):
            return 0 <= r < rows and 0 <= c < cols and grid[r][c] == 1

 
        if not grid or not grid[0]:
            return 0


        rows = len(grid)
        cols = len(grid[0])
        fresh = 0
        directions = [(0,1), (1,0), (-1,0), (0,-1)]
        queue = deque()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    queue.append((r,c))
        
        time = 0
        if fresh ==0:
            return time 
        while queue:
            time += 1
            for _ in range(len(queue)):
                r, c = queue.popleft()
                
                for dr, dc in directions:
                    nr, nc = r+dr, c+dc

                    if valid(nr,nc):
                        grid[nr][nc] = 2
                        queue.append((nr,nc))
                        fresh -= 1
                        if fresh == 0:
                            return time
        return -1





