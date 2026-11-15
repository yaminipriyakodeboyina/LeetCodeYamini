class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:


        '''
            bfs

            0

            queue
                1
                level distance form 1 to 0

            iterate over teh rows
                iterate over the cols:
                    add to teh quee if 0

            bfs
                store level in the grid

            return grid

        '''

        rows = len(mat)
        cols = len(mat[0])
        queue = deque()

        for r in range(rows):
            for c in range(cols):
                if mat[r][c] == 0:
                    queue.append((r,c))      
                else:
                    mat[r][c] = -1
        directions = [(1,0),(0,1),(-1,0),(0,-1)]
        level = 0

        while queue:
            level += 1
            for _ in range(len(queue)):
                r, c = queue.popleft()

                for dr, dc in directions:
                    nr, nc = r+dr, c+dc

                    if 0 <= nr < rows and 0 <= nc < cols and mat[nr][nc] == -1:
                        queue.append((nr,nc))
                        mat[nr][nc] = level
        return mat


        '''
        00
        01

        queue           r   c   mat     level
        (0,0)(0,1)                          1
        (1,0) (1,1)

        (1,0)(1,1)      0   0           

        '''
                




























        # def valid(row, col):
        #     return 0 <= row < m and 0 <= col < n
        
        # matrix = [row[:] for row in mat]
        # m = len(matrix)
        # n = len(matrix[0])
        # queue = deque()
        # seen = set()
        
        # for row in range(m):
        #     for col in range(n):
        #         if matrix[row][col] == 0:
        #             queue.append((row, col, 0))
        #             seen.add((row, col))
        
        # directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        

        # while queue:
        #     r, c, steps = queue.popleft()

        #     for dr, dc in directions:

        #         nr, nc = r+dr, c+dc

        #         if valid(nr, nc) and (nr,nc) not in seen and mat[nr][nc] == 1:
        #             queue.append((nr, nc, steps+1))
        #             seen.add((nr, nc))
        #             matrix[nr][nc] = steps+1
        # return matrix