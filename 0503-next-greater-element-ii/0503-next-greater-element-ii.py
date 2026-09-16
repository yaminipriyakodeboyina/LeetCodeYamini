class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:


        '''
        3,2,5,4
        0,1,2,3
        
        3-2
        2-1
        4-2
        5- -1

        2   4   1   3   1   2   4   1   3   1

        4                       4       3   1             

        4       3   4    2    4     3


        result = [0]*n
        nums + nums
        iterate over the nums:
            while stack ans stack[-1] < nums:
                pop
                if i<= n:
                add to the ans


        '''


        double_nums = nums + nums
        stack = []
        ans = [-1]*len(nums)
        for i, num in enumerate(double_nums):

            while stack and double_nums[stack[-1]] < num:
                index = stack.pop()
                if index < len(nums):
                    ans[index] = num
            stack.append(i)
        return ans



        # res = [-1] * len(nums)
        # stack = []
        # n = len(nums)

        # for i in range(2 * n):
        #     index = i % n

        #     while stack and nums[stack[-1]] < nums[index]:
        #         res[stack.pop()] = nums[index]

        #     if i < n:
        #         stack.append(index)

        # return res
       