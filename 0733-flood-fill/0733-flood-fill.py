class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        '''
        DFS

        directions = [[1,0],[0,1],[-1,0],[0,-1]]
        def DFS(r,c):
            for x,y in directions:
                if -1 < r+x < len(image) and -1 < c+y < len(image[0]):
                    if image[r+x][c+y] == original_color:
                        image[r+x][c+y] = color
                        DFS(r+x,c+y)
        
        original_color = image[sr][sc]
        return image
        '''


        # directions = [[1,0],[0,1],[-1,0],[0,-1]]
        # def DFS(r,c):
        #     nonlocal image
        #     for x,y in directions:
        #         if -1 < r+x < len(image) and -1 < c+y < len(image[0]):
        #             if image[r+x][c+y] == original_color:
        #                 image[r+x][c+y] = color
        #                 DFS(r+x,c+y)
        
        # original_color = image[sr][sc]
        # if original_color == color:
        #     return image
        # image[sr][sc] = color
        # DFS(sr,sc)
        # return image




        original_color = image[sr][sc]
        if original_color == color:
            return image
        rows, cols = len(image), len(image[0])
        directions = [[1,0],[0,1],[-1,0],[0,-1]]


        def dfs(r,c):

            if 0 > r or r > rows-1 or 0 > c or c > cols -1:
                return

            if image[r][c] != original_color:
                return
            
            image[r][c] = color

            for dx,dy in directions:
                dfs(r+dx, c+dy)
            
        dfs(sr,sc)
        return image






        # TC O(mn)
        #SC O(mn)
        