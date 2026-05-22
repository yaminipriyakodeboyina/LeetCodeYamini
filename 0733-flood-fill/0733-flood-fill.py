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


        directions = [[1,0],[0,1],[-1,0],[0,-1]]
        def DFS(r,c):
            nonlocal image
            for x,y in directions:
                if -1 < r+x < len(image) and -1 < c+y < len(image[0]):
                    if image[r+x][c+y] == original_color:
                        image[r+x][c+y] = color
                        DFS(r+x,c+y)
        
        original_color = image[sr][sc]
        if original_color == color:
            return image
        image[sr][sc] = color
        DFS(sr,sc)
        return image
        