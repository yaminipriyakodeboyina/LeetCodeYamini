class Solution:
    def maximalRectangle(self, matrix: List[List[str]]) -> int:

        def cal_max_area(heights):
            nonlocal  max_area # 1
            stack = [-1]

            for c in range(cols): # 
                while stack[-1] != -1 and heights[stack[-1]] > heights[c]:
                    area = heights[stack.pop()]*(c-stack[-1]-1)
                    max_area = max(max_area, area)
                stack.append(c)
            while stack[-1] != -1:
                area = heights[stack.pop()]*(len(heights)-stack[-1]-1)
                max_area = max(max_area, area)



        rows = len(matrix)
        cols = len(matrix[0])

        max_area = 0
        heights = [0] * cols
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == "1":
                    heights[c] += int(matrix[r][c]) # 1 0 1 0 0
                else:
                    heights[c] = 0
            cal_max_area(heights)

        return max_area

        