class Solution:
    def wallsAndGates(self, rooms: list[list[int]]) -> None:
        """
        Do not return anything, modify rooms in-place instead.
        """
        

        '''
        wall, gates and empty rooms
        
        nearest gate length for all the rooms

        (rows *cols)**2

        multi sorce bfs form the rooms

        Put all gate cells in the queue
        
        Do bfs
            while queue
                popleft
                explore neighbors
                    isValid and == inf
                        assign cell with val+1
                        add to the queue
            
    

        time complexity O(rows*cols)
        space complexity O(rows*cols)
        '''
        def isValid(r,c):
            return 0 <= r < rows and 0 <= c < cols
            
        rows = len(rooms)
        cols = len(rooms[0])
        INF = 2147483647
        directions = [(1,0),(-1,0), (0,1), (0,-1)]
        queue = deque()

        for r in range(rows):
            for c in range(cols):

                if rooms[r][c] == 0:
                    queue.append((r,c))

        
        while queue:
            r, c = queue.popleft()
            dist = rooms[r][c]

            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                if isValid(nr, nc) and rooms[nr][nc] == INF:
                    rooms[nr][nc] = dist+1
                    queue.append((nr,nc))
        
        return






