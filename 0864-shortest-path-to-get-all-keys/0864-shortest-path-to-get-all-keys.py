class Solution:
    def shortestPathAllKeys(self, grid: List[str]) -> int:


        '''
            empty cells,
            walls
            starting point

            goal , collect all keys

            nodes are cells
            edges direct north, south ,east , west

            start , adding queu
            collect the key in set collectedKeys
            not locked , blockedKey
            if found key in the way, unblock and add to the queue


            get all keys 


            [[.k,,.],
            [l,#..],
            @,,.,]

        '''
        directions = [(0,1),(0,-1),(-1,0),(1,0)]
        rows = len(grid)
        cols = len(grid[0])
        max_keys = 0
        queue = deque()
        for i in range(len(grid)):
            for j in range(len(grid[0])):

                if grid[i][j] == "@":
                    queue.append((i,j,frozenset()))
                elif grid[i][j].islower():
                    max_keys+=1

        visited = set(queue)
        moves =0
        while queue:
            
            for _ in range(len(queue)):
                r,c, keys_so_far = queue.popleft()
                if max_keys == len(keys_so_far):
                    return moves
                for dr, dc in directions:
                    nr, nc = r+dr, c+dc
                    new_keys_so_far = keys_so_far
                    if 0<= nr < rows and 0<=nc <cols and (nr,nc,keys_so_far) not in visited and grid[nr][nc]!= "#":
                        if grid[nr][nc].islower():
                            new_keys_so_far = keys_so_far | {grid[nr][nc]}

                        elif grid[nr][nc].isupper():
                            if grid[nr][nc].lower() not in keys_so_far:
                                continue
                        
                        queue.append((nr,nc,new_keys_so_far))
                        visited.add((nr,nc,new_keys_so_far))
            moves+=1
        return -1






        