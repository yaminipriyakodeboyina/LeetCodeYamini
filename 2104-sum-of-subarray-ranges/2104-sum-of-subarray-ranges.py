class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:

        '''

        3,1,2,5,6

        3,1,2,5,6
        
        3,1 - 2
        3,1,2 - 2
        3,1,2,5 - 4
        3,1,2,5,6 - 5

        1,2 - 1
        1,2,5- 4
        
        3,1,2

        1
        stack
        iterate over the nums +1:
            while stack and stack[-1] >= current
                mid = = pop
                left = stack[-1]
                right = current
                count  =(mid-left)+(right-mid)
                min_sum = count*arr[mid]
            return 

        iterate over the nums +1:
            while stack and stack[-1] <= current
                mid = = pop
                left = stack[-1]
                right = current
                count  =(mid-left)+(right-mid)
                min_sum = count*arr[mid]
            stack.append
            return 
        '''
        n = len(nums)
        stack = []
        min_sum = 0
        for i in range(n+1):
            current = nums[i] if i < n else float("-inf")
            
            while stack and nums[stack[-1]] >= current:
                
                mid = stack.pop()
                left = stack[-1] if stack else -1
                right = i

                count = (mid-left)*(right-mid)
                min_sum += count*(nums[mid])
            stack.append(i)
        
        max_sum = 0
        stack = []
        for i in range(n+1):
            current = nums[i] if i < n else float("inf")
            
            while stack and nums[stack[-1]] <= current:
                
                mid = stack.pop()
                left = stack[-1] if stack else -1
                right = i

                count = (mid-left)*(right-mid)
                max_sum += count*nums[mid]
            stack.append(i)

        return max_sum-min_sum
                




        