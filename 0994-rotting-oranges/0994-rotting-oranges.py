class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        '''
        iterate over the grid
            keep rotten oranges into queue

            cal no of fresh oracges
        while queue:
            for length of queue:
                popleft

                for nei_ of node:
                    if they are within range and  fresh:
                            make themrotten
                            fresh oranges -=1
            time += 1
            return time-1 if fresh ==0 or -1
        Time complexity O(n^2) 
        space comple O(n^2)


        '''
        
        rows = len(grid)
        cols = len(grid[0])
        directions = [(1,0),(-1,0),(0,1),(0,-1)]

        queue = deque()
        fresh_oranges = 0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    queue.append((i,j))
                elif grid[i][j] == 1:
                    fresh_oranges+=1
        timer = 0

        while queue:
            change = False
            for _ in range(len(queue)):
                r, c = queue.popleft()
                

                for dr,dc in directions:
                    nr, nc = r+dr, c+dc

                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh_oranges -= 1
                        change = True
                        queue.append((nr, nc))
            if change:
                timer += 1
        
        return timer if fresh_oranges == 0 else -1




















        

        # '''
        # bfs

        # bfs from the rooten cell
        # calculate the timer +1 for each level
        # after complete bfs

        # pass on the grid, to validate if any cell has 1(fresh orance) if has return -1 or return cal timer 
        # def bfs(rotten):
        #     nonlocal timer
        #     queue = dequeu(rotten)
        #     direction = [[1,0],[0,1],[-1,0],[0,-1]]
        #     while queue:
        #         for i in range(len(queue)):
        #             r, c = queue.popleft()
        #             for dx, dy in directions:
        #                 nr, nc = r+dx, c+dy
        #                 if 0 > nr or nr > rows-1 or 0 > nc or nc > cols -1 or grid[nr][nr] != 1:
        #                     continue
        #                 grid[nr][nc] = 2
        #                 queue.append([nr, nc])
        #         timer +=1

        # rows = len(grid)
        # cols = len(grid[0])
        # timer =0
        # rotten = []
        # for i in range(rows):
        #     for j in range(cols):
        #         if grid[i][j] == 2:
        #             rotten.append([i,j])
        # dfs(rotten)
        # return timer
        # '''

        # def bfs(rotten):
        #     nonlocal timer, ones
        #     queue = deque(rotten) # (0,0)
        #     directions = [[1,0],[0,1],[-1,0],[0,-1]] # 4
        #     while queue:
        #         rotten = False
        #         for i in range(len(queue)):
        #             r, c = queue.popleft() # 1,0. 0,1 , 1,1 2,0
        #             for dx, dy in directions:
        #                 nr, nc = r+dx, c+dy
        #                 if 0 > nr or nr > rows-1 or 0 > nc or nc > cols -1 or grid[nr][nc] != 1:
        #                     continue
        #                 grid[nr][nc] = 2
        #                 ones -= 1
        #                 rotten = True
        #                 queue.append([nr, nc])
        #         if rotten:
        #             timer += 1

        # rows = len(grid)
        # cols = len(grid[0])
        # timer = 0
        # rotten = []
        # ones = 0
        # if rows == 0 or cols == 0:
        #     return -1

        # for i in range(rows):
        #     for j in range(cols):
        #         if grid[i][j] == 2:
        #             rotten.append([i,j])
        #         elif grid[i][j] == 1:
        #             ones+=1
        # # if zeros == rows*cols:
        # #     return -1
        # bfs(rotten) #(0,0)

        # return timer if ones <= 0 else -1

        # #TC O(nm) and SC O(nm)


        # # O(mn)  


        