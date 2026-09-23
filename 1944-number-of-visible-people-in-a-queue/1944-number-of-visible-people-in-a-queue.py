class Solution:
    def canSeePersonsCount(self, heights: list[int]) -> list[int]:

        '''

        74283516

        86
        monotonic decreasing stack

        10 8 5 11can you    
        '''

        # stack = []
        # n = len(heights)
        # result = [0]*n
        # for i in range(len(heights)):
        #     while stack and heights[stack[-1]] < heights[i]:
        #         index = stack.pop()
        #         result[index] = i-index
        #     stack.append(i)
        
        # while stack:
        #     index = stack.pop()
        #     result[index] = n-1-index
        # return result


        n = len(heights)
        stack = []
        result = [0]*n

        for i in range(n-1, -1 ,-1):
            while stack and stack[-1] < heights[i]:
                stack.pop()
                result[i] += 1        
            if stack:
                result[i] += 1
            stack.append(heights[i])
        return result


            
        