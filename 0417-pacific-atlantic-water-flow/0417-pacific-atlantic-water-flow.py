class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:


        '''
        cells can both flow to pacfic and atlantic ocean


        bfs from pacific edge

        bfs from atlantic edge

        find the intersection


        '''
        def isValid(r,c):
            return (0 <= r < rows and 0 <= c < cols)

        def bfs(queue):
            visited = set()

            visited = set(queue)

            while queue:

                r,c = queue.popleft()

                for dr,dc in directions:
                    nr, nc = r+dr, c+dc

                    if isValid(nr, nc) and (nr,nc) not in visited and heights[r][c] <= heights[nr][nc]:
                        queue.append((nr,nc))
                        visited.add((nr,nc))
            return visited


        if not heights or not heights[0]:
            return None
        rows = len(heights)
        cols = len(heights[0])
        directions = [(0,1),(1,0),(-1,0),(0,-1)]

        pacificQueue = deque()

        atlanticQueue = deque()

        for r in range(rows):
            pacificQueue.append((r,0))
            atlanticQueue.append((r, cols-1))

        for c in range(cols):
            pacificQueue.append((0,c))
            atlanticQueue.append((rows-1, c))

        pacificNodes = bfs(pacificQueue)
        atlanticNodes = bfs(atlanticQueue)

        result = []

        for node in pacificNodes:
            if node in atlanticNodes:
                result.append(node)
        
        return result




        