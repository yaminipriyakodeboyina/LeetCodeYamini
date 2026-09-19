class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:


        '''
        
        nums

        n in nums

        nums = nums + nums
        stack
        iterate over the nums:
            while stack and stack[-1] < num:
                    pop from the value form stack
                    if i < len(nums)
                        result [i] = nums[1]
            stack.append(nums[i])
        '''
        n = len(nums)
        nums = nums+nums
        
        result = [-1]*n
        stack = []
        for i in range(len(nums)):    
            while stack and nums[stack[-1]] < nums[i]:
                index = stack.pop()
                if index < n:
                    result[index] = nums[i]
            stack.append(i)
        return result
        