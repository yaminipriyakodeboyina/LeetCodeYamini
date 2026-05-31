class Solution:
    def maximalRectangle(self, matrix: List[List[str]]) -> int:
        '''
        2d
        1 0  2 1 1
        2 0. 2 1.1
        3 1  3 2.2
        4 0. 0 3 0

        '''

        def calculateMaxArea(heights):
            nonlocal max_area
            stack = []
            for i in range(cols):
                while stack and heights[stack[-1]] >= heights[i]:
                    h = heights[stack.pop()]
                    left = stack[-1] if stack else -1
                    max_area = max(max_area, (i-left-1)*h)
                stack.append(i)
            while stack:
                h = heights[stack.pop()]
                left = stack[-1] if stack else -1
                max_area = max(max_area, (cols-left-1)*h)



        
        max_area = 0
        rows = len(matrix)
        cols = len(matrix[0])
        heights = [0] * cols

        for i in range(rows):
            for j in range(cols):
                heights[j] = heights[j] + 1 if matrix[i][j] == "1" else 0
            calculateMaxArea(heights)
        return max_area
        

        

        
        