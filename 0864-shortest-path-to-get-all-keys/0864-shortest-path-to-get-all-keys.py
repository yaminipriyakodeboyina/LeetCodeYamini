class Solution:
    def shortestPathAllKeys(self, grid: List[str]) -> int:

        keys = 0
        start = None
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j].islower():
                    keys += 1
                elif grid[i][j] == "@":
                    start = (i,j)


        
        directions = [(1,0), (0,1), (0,-1), (-1,0)]
        targetMask = (1 << keys) - 1

        startNode = (start[0],start[1],0)
        queue = deque([startNode])

        visited = set()
        visited.add(startNode)
        rows = len(grid)
        cols = len(grid[0])

        level = 0
        while queue:

            for _ in range(len(queue)):
                x, y, keymask = queue.popleft()

                if keymask == targetMask:
                    return level

                for dx, dy in directions:
                    nx, ny = x+dx, y+dy

                    if 0 > nx or nx >= rows or 0 > ny or ny >= cols or grid[nx][ny] == "#":
                        continue
                    new_keymask = keymask
                    if grid[nx][ny].isupper():
                        key_num = ord(grid[nx][ny].lower()) - ord('a')
                        if (keymask >> key_num) & 1 == 0:
                            continue
                    elif grid[nx][ny].islower():
                        key_num = ord(grid[nx][ny]) - ord('a')
                        new_keymask |= (1 << key_num)

                    if (nx, ny, new_keymask) not in visited:
                        visited.add((nx, ny, new_keymask))
                        queue.append((nx, ny, new_keymask))
            level += 1
        return -1

                    






















        '''
        grid
        . = empty
        # wall
        @ starting point

        can pick key
        cannot way into lock without key

        lowest no of moves

        @ - bfs
        key collect it and store in set
        lock - 
            check in the keyset, appendto queue


        if len(keySet) == len(k)
        grid, k

        state = (node, keys)
        '''
        # keys = 0
        # start = None
        # for i in range(len(grid)):
        #     for j in range(len(grid[0])):
        #         if grid[i][j].islower():
        #             keys+=1
        #         elif grid[i][j] == "@":
        #             start = (i,j)

        # if start == None:
        #     return -1
        # rows = len(grid)
        # cols = len(grid[0])
        # directions = [(1,0), (0,1), (0,-1), (-1,0)]
        # queue = deque([start])
        # visited = [[False]*cols for _ in range(rows)]

        # visited[start[0]][start[1]] = False

        # keysCollected = set()
        # level = 0
        # while queue:
        #     for _ in range(len(queue)):
        #         r, c = queue.popleft()
        #         if grid[r][c].islower():
        #             keysCollected.add(grid[r][c])
        #         if len(keysCollected) == keys:
        #             return level
                
        #         for dx, dy in directions:
        #             nr, nc = r + dx, c + dy
                    
        #             if  0 > nr or nr >= rows or 0 > nc or nc >= cols or grid[nr][nc] == "#" or visited[nr][nc] == True:
        #                 continue
                    
        #             if grid[nr][nc].isupper() and grid[nr][nc].lower() not in keysCollected:
        #                 continue

        #             queue.append((nr,nc))
        #             visited[nr][nc] = True
            
        #     level += 1 

        # return -1


        # keys = 0
        # start = None
        # for i in range(len(grid)):
        #     for j in range(len(grid[0])):
        #         if grid[i][j].islower():
        #             keys+=1
        #         elif grid[i][j] == "@":
        #             start = (i,j)

        # if start == None:
        #     return -1
        # rows = len(grid)
        # cols = len(grid[0])
        # keymask = 0
        # directions = [(1,0), (0,1), (0,-1), (-1,0)]
        # queue = deque([(start[0], start[1],keymask)])
        # visited = set()

        # visited.add((0,0,keymask))

        
        # level = 0
        # while queue:
        #     for _ in range(len(queue)):
        #         r, c, keymask = queue.popleft()
        #         if len(keymask) == keys:
        #             return level
                
        #         for dx, dy in directions:
        #             nr, nc = r + dx, c + dy
                    
        #             if  0 > nr or nr >= rows or 0 > nc or nc >= cols or grid[nr][nc] == "#" or visited() == True:
        #                 continue
                    
        #             if grid[nr][nc].isupper() and grid[nr][nc].lower() not in keymask:
        #                 continue
        #             new_keymask= keymask.copy()
        #             if grid[nr][nc].islower():
        #                 new_keymask.add(grid[nr][nc])

        #             queue.append((nr,nc, new_keymask))
        #             visited.append(nr, nc, new_keymask)
            
        #     level += 1 

        # return -1

