class Solution:
    def largestIsland(self, grid: List[List[int]]) -> int:


        '''
        iterate through the grid
            choose the cells with 0 to 1
            change visited to 2
            do dfs
            revert vsited to 1
            get the area
            get max

        Tc O(k)*O(n^2-k)
        SC O(n^2)



        '''

        '''
        iterate throgh the grid and groups the islands with uniqueid
        2,3...
        no islands return 1
        evreything 1 island resturn n^2
        if n^2 -1 , return n^2

        iterate through 0
        and checks the surrounding(vertical, horizontal directions) and to the sum and find the largest
        TC O(n^2)
        SC O(n^2)

    
        '''

        def dfs(r,c):
            grid[r][c] = island_id
            area = 1
            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    area += dfs(nr, nc)
            return area


      
        rows = len(grid)
        cols = len(grid[0])
        directions = [(1,0),(-1,0),(0,-1),(0,1)]
        island_id = 2
        area_dict = defaultdict(int)
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    area = dfs(r,c)
                    area_dict[island_id] = area
                    island_id += 1
        

        if not area_dict:
            return 1
        elif len(area_dict)==1 and area_dict[2] in (rows*cols,(rows*cols)-1):
            return rows*cols
        result = 0
        for r in range(rows):
            for c in range(cols):
                visited = set()
                max_area = 0
                if grid[r][c] == 0:
                    for dr, dc in directions:
                        nr, nc = r+dr, c+dc

                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] > 1 and grid[nr][nc] not in visited:
                            max_area += area_dict[grid[nr][nc]]
                            visited.add(grid[nr][nc])
                result = max(result, max_area)
        return result+1



