class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        '''
        stack = [-1]
        result = float("-inf")
        for i in range(len(heights)):

            while stack[-1] != -1 and heights[stack[-1]] > heights[i]:
                top = stack.pop()
                result = max(nums[top]*(i-stack[-1]-1))

            stack.append(height[i])

        while stack[-1] != -1:
            top = stack.pop()
                result = max(nums[top]*(len(heights)-stack[-1]-1))

        return result
        '''

        stack = [-1]
        result = float("-inf")
        l = len(heights)
        for i in range(l):

            while stack[-1] != -1 and heights[stack[-1]] > heights[i]:
                top = stack.pop()
                result = max(result,heights[top]*(i-stack[-1]-1))
            stack.append(i)

        while stack[-1] != -1:
            top = stack.pop()
            result = max(result,heights[top]*(l-stack[-1]-1))
        return result

