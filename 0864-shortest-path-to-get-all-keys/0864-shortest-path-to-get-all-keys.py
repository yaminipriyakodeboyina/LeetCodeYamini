class Solution:
    def shortestPathAllKeys(self, grid: List[str]) -> int:


        '''

        "."
        way
        start
        lower 
        upeer

        

        itearte over the grid
            find @
            assign to start
            find no of keys
        
        state (r,c,keys, 0) < bitmask


        while queue:
            popleft
            keys == final key_mask
                return steps
            explore nei:
                if nei within the boarder and not wal:
                    if letter is lowercase:
                        update key in newstate
                    
                    elif uppper:
                        check dkey not exist:
                            continue
                    (nr, nc ,new_keys) not in visited:
                        append (nr, nc ,new_keys, steps+1) to queue

        return -1

                        
        '''

        rows = len(grid)
        cols = len(grid[0])
        directions = [(0,1),(1,0),(0,-1),(-1,0)]
        start = None
        key_count = 0
        for i in range(rows):
            for j in range(cols):

                if grid[i][j] == "@":
                    start = (i,j)
                elif grid[i][j].islower():
                    key_count += 1

        final_mask = (1 << key_count) -1

        queue = deque() 
    
        start_state = (start[0], start[1], 0, 0)

        queue.append(start_state)

        visited = set()
        visited.add((start[0], start[1], 0))


        while queue:

            r, c, key_mask, steps = queue.popleft()

            if key_mask == final_mask:
                return steps

            for dr, dc in directions:

                nr, nc = r+dr, c+dc

                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#":
                    
                    
                    new_key_mask = key_mask

                    if grid[nr][nc].islower():
                        key = ord(grid[nr][nc]) - ord('a')
                        new_key_mask |= 1<<key

                    elif grid[nr][nc].isupper():
                        key = ord(grid[nr][nc].lower()) - ord('a')
                        if new_key_mask >>  key & 1 ==0:
                            continue

                    new_state = (nr, nc, new_key_mask)

                    if new_state in visited:
                        continue
                    
                    visited.add(new_state)
                    queue.append((nr, nc, new_key_mask, steps+1))

        return -1












        # '''
        # lowest no of moves
        # bfs
        # state (node,keys)
        # level

        # iterating over the grid
        #     cal no of lower letters
        #     get start positions

        # bfs

        # keys = 0

        # '''
        # keys = 0
        # rows = len(grid)
        # cols = len(grid[0])
        # key_num = 0
        # start = None
        # for r in range(rows):
        #     for c in range(cols):
        #         if grid[r][c].islower():
        #             key_num += 1
        #         elif grid[r][c] == "@":
        #             start = (r,c)

        # directions = [(1,0),(-1,0),(0,1),(0,-1)]
        # target_mask = (1<<key_num)-1
        # queue = deque([(start[0],start[1],0)])

        # visited = set()
        # visited.add((start[0],start[1],0))
        # level = 0
        # while queue:
        #     n = len(queue)
        #     for _ in range(n):
        #         r, c, keymask = queue.popleft()
                
        #         if keymask == target_mask:
        #             return level
                
        #         for dr, dc in directions:
        #             nr, nc = r+dr, c+dc
        #             next_mask = keymask
        #             if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#":
        #                 if grid[nr][nc].islower():
        #                     key = ord(grid[nr][nc]) - ord('a')
        #                     next_mask |= 1 << key
        #                 elif grid[nr][nc].isupper():
        #                     char_key = grid[nr][nc].lower()
        #                     key = ord(char_key)- ord('a')
        #                     if next_mask >> key & 1 == 0:
        #                         continue
        #                 if (nr,nc,next_mask) not in visited:
        #                     queue.append((nr,nc,next_mask))
        #                     visited.add((nr,nc,next_mask))
        #     level+=1
        # return -1
 
                









        # # keys = 0
        # # start = None
        # # for i in range(len(grid)):
        # #     for j in range(len(grid[0])):
        # #         if grid[i][j].islower():
        # #             keys += 1
        # #         elif grid[i][j] == "@":
        # #             start = (i,j)


        
        # # directions = [(1,0), (0,1), (0,-1), (-1,0)]
        # # targetMask = (1 << keys) - 1

        # # startNode = (start[0],start[1],0)
        # # queue = deque([startNode])

        # # visited = set()
        # # visited.add(startNode)
        # # rows = len(grid)
        # # cols = len(grid[0])

        # # level = 0
        # # while queue:

        # #     for _ in range(len(queue)):
        # #         x, y, keymask = queue.popleft()

        # #         if keymask == targetMask:
        # #             return level

        # #         for dx, dy in directions:
        # #             nx, ny = x+dx, y+dy

        # #             if 0 > nx or nx >= rows or 0 > ny or ny >= cols or grid[nx][ny] == "#":
        # #                 continue
        # #             new_keymask = keymask
        # #             if grid[nx][ny].isupper():
        # #                 key_num = ord(grid[nx][ny].lower()) - ord('a')
        # #                 if (keymask >> key_num) & 1 == 0:
        # #                     continue
        # #             elif grid[nx][ny].islower():
        # #                 key_num = ord(grid[nx][ny]) - ord('a')
        # #                 new_keymask |= (1 << key_num)

        # #             if (nx, ny, new_keymask) not in visited:
        # #                 visited.add((nx, ny, new_keymask))
        # #                 queue.append((nx, ny, new_keymask))
        # #     level += 1
        # # return -1

                    






















        # # '''
        # # grid
        # # . = empty
        # # # wall
        # # @ starting point

        # # can pick key
        # # cannot way into lock without key

        # # lowest no of moves

        # # @ - bfs
        # # key collect it and store in set
        # # lock - 
        # #     check in the keyset, appendto queue


        # # if len(keySet) == len(k)
        # # grid, k

        # # state = (node, keys)
        # # '''
        # # # keys = 0
        # # # start = None
        # # # for i in range(len(grid)):
        # # #     for j in range(len(grid[0])):
        # # #         if grid[i][j].islower():
        # # #             keys+=1
        # # #         elif grid[i][j] == "@":
        # # #             start = (i,j)

        # # # if start == None:
        # # #     return -1
        # # # rows = len(grid)
        # # # cols = len(grid[0])
        # # # directions = [(1,0), (0,1), (0,-1), (-1,0)]
        # # # queue = deque([start])
        # # # visited = [[False]*cols for _ in range(rows)]

        # # # visited[start[0]][start[1]] = False

        # # # keysCollected = set()
        # # # level = 0
        # # # while queue:
        # # #     for _ in range(len(queue)):
        # # #         r, c = queue.popleft()
        # # #         if grid[r][c].islower():
        # # #             keysCollected.add(grid[r][c])
        # # #         if len(keysCollected) == keys:
        # # #             return level
                
        # # #         for dx, dy in directions:
        # # #             nr, nc = r + dx, c + dy
                    
        # # #             if  0 > nr or nr >= rows or 0 > nc or nc >= cols or grid[nr][nc] == "#" or visited[nr][nc] == True:
        # # #                 continue
                    
        # # #             if grid[nr][nc].isupper() and grid[nr][nc].lower() not in keysCollected:
        # # #                 continue

        # # #             queue.append((nr,nc))
        # # #             visited[nr][nc] = True
            
        # # #     level += 1 

        # # # return -1


        # # # keys = 0
        # # # start = None
        # # # for i in range(len(grid)):
        # # #     for j in range(len(grid[0])):
        # # #         if grid[i][j].islower():
        # # #             keys+=1
        # # #         elif grid[i][j] == "@":
        # # #             start = (i,j)

        # # # if start == None:
        # # #     return -1
        # # # rows = len(grid)
        # # # cols = len(grid[0])
        # # # keymask = 0
        # # # directions = [(1,0), (0,1), (0,-1), (-1,0)]
        # # # queue = deque([(start[0], start[1],keymask)])
        # # # visited = set()

        # # # visited.add((0,0,keymask))

        
        # # # level = 0
        # # # while queue:
        # # #     for _ in range(len(queue)):
        # # #         r, c, keymask = queue.popleft()
        # # #         if len(keymask) == keys:
        # # #             return level
                
        # # #         for dx, dy in directions:
        # # #             nr, nc = r + dx, c + dy
                    
        # # #             if  0 > nr or nr >= rows or 0 > nc or nc >= cols or grid[nr][nc] == "#" or visited() == True:
        # # #                 continue
                    
        # # #             if grid[nr][nc].isupper() and grid[nr][nc].lower() not in keymask:
        # # #                 continue
        # # #             new_keymask= keymask.copy()
        # # #             if grid[nr][nc].islower():
        # # #                 new_keymask.add(grid[nr][nc])

        # # #             queue.append((nr,nc, new_keymask))
        # # #             visited.append(nr, nc, new_keymask)
            
        # # #     level += 1 

        # # # return -1

