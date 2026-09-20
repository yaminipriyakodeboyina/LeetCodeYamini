class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:

        '''
        3,2,1,4,5

        stack

        -1 2

        3* (i-stack[-1]-1)
        
        iterate over the nums+!
            current -inf
            use a monotonic increasing stack
            if stack[-1] > nums
                pop amd cal the area
                save the max
        

        '''
        
        nums = heights
        n = len(nums)
        if n ==0:
            return 0
        stack = []
        max_area = float("-inf")
        
        for i in range(n+1):
            
            current = nums[i] if i < n else float("-inf")

            while stack and nums[stack[-1]] > current:
                index = stack.pop()
                prev = stack[-1] if stack else -1
                area = nums[index] * (i-prev-1)
                max_area = max(max_area, area)
            if i < n:
                stack.append(i)
        return max_area
            





















        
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
        # n = len(heights)
        # if n == 0:
        #     return 0
        # result = float("-inf")
        # stack = [-1]
        
        # for i in range(n+1):
        #     current_height = heights[i] if i < n else float("-inf")
        #     while stack[-1] != -1 and heights[stack[-1]] > current_height:
        #         index = stack.pop()
        #         width = i-stack[-1]-1
        #         result = max(result, heights[index] * width)
        #     stack.append(i)

        # return result


