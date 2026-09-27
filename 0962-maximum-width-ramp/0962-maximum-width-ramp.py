class Solution:
    def maxWidthRamp(self, nums: List[int]) -> int:


        # '''
        # stack

        # j-i


        # 6,8

        # n = len()
        # for i in range()



        # i < j 

        # nums[i <= nums[j]]
        # 4,2,6,3,5

        # 42





        # '''

        # # n = len(nums)
        # # stack = []
        
        # # for i in range(n):
        # #     if not stack or nums[stack[-1]] > nums[i]:
        # #         stack.append(i)     


        # # result = 0
        # # for i in range(n-1, -1, -1):
        # #     while stack and nums[stack[-1]] <= nums[i]:
        # #         result = max(result, i-stack.pop())
        # # return result

        # n = len(nums)
        # stack = []
        # result = 0
        # for i in range(n):
        #     if not stack or nums[stack[-1]] > nums[i]:
        #         stack.append(i)
        
        # for i in range(n-1, -1, -1):
        #     while stack and nums[stack[-1]] <= nums[i]:
        #         result = max(result, i-stack.pop())
        # return result


        stack = []
        n = len(nums)
        result = 0
        for i in range(n):
            if not stack or nums[stack[-1]] > nums[i]:
                stack.append(i)

        for i in range(n-1,-1,-1):
            while stack and nums[stack[-1]] <= nums[i]:
                index = stack.pop()
                result = max(result, i-index)
        return result


        