class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:

        '''
        monotonic stack

        '''

        stack = [-1]
        area = 0
        for i in range(len(heights)):
            while stack[-1]!= -1 and heights[stack[-1]] >= heights[i]:
                index = stack.pop()
                area = max((i-stack[-1]-1)*heights[index], area)
            stack.append(i)

        while stack[-1] != -1:
            index = stack.pop()
            area = max(area,(len(heights)-stack[-1]-1)*heights[index])
        return area



        
        