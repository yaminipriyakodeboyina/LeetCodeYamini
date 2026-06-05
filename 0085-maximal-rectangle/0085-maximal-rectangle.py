class Solution:
    def maximalRectangle(self, matrix: List[List[str]]) -> int:
        '''

        height[]*n

        min stack
        for i in range(n):
            while stack and stack[-1] > h[i]
                max_area= (max_area,tack[i].pop*h)
            stack.append(i)
        return max_area

        '''
        def cal_max_area(height):
            nonlocal max_area
            stack = []
            for i in range(cols):
                while stack and height[stack[-1]] > height[i]:
                    h = height[stack.pop()]
                    prev = stack[-1] if stack else -1
                    w = i - prev - 1
                    max_area = max(max_area, w*h)
                stack.append(i)
            while stack:
                h = height[stack.pop()]
                prev = stack[-1] if stack else -1
                w = cols - prev - 1
                max_area = max(max_area, w*h)



        rows = len(matrix)
        cols = len(matrix[0])
        height = [0 for _ in range(cols)]
        max_area = 0

        for row in range(rows):
            for col in range(cols):
                if matrix[row][col] == "1":
                    height[col] += int(matrix[row][col])
                else:
                    height[col] = 0
            cal_max_area(height)
        return max_area

        