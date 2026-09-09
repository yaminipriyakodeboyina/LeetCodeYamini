class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        
        '''

        len(height)== 0 return 0
        nmax rectagle can horizontal orvertical

        start with every index and cal the max area of the rectangle
        time complexity O(n)

        stack

        monotomic increasing stack

        iterate over the stack
            while stack and stack[-1] > nums[i]
                heighest = stack.pop()
            result = max(result, height* i- stack(-1))
            append nums[i] to the stack

        while stack pop each elemnt
            cal towards result max

        return the result
            
        Time complexity O(n) n = no of elemnts in heights
        Space compelxity = O(n)

        '''
        n = len(heights)
        if n == 0:
            return 0
        result = float("-inf")
        stack = [-1]
        for i in range(n):
            while stack[-1] != -1 and heights[stack[-1]] >= heights[i]:
                index = stack.pop()
                width = i-stack[-1]-1
                result = max(result, heights[index] * width)
            stack.append(i)

        while stack[-1] != -1:
            index = stack.pop()
            width = n-stack[-1]-1
            result = max(result, heights[index] * width)

        return result


