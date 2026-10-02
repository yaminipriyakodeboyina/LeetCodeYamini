class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:




        def valid(row, col):
            return 0 <= row < m and 0 <= col < n
        
        matrix = [row[:] for row in mat]
        m = len(matrix)
        n = len(matrix[0])
        queue = deque()
        seen = set()
        
        for row in range(m):
            for col in range(n):
                if matrix[row][col] == 0:
                    queue.append((row, col, 0))
                    seen.add((row, col))
        
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        

        while queue:
            r, c, steps = queue.popleft()

            for dr, dc in directions:

                nr, nc = r+dr, c+dc

                if valid(nr, nc) and (nr,nc) not in seen and mat[nr][nc] == 1:
                    queue.append((nr, nc, steps+1))
                    seen.add((nr, nc))
                    matrix[nr][nc] = steps+1
        return matrix