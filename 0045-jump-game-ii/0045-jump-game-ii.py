class Solution:
    def jump(self, nums: List[int]) -> int:


        '''

        nums
        2, 3, 1, 1,4
        0. 1

        dynamic programmming

        cur_far, cur_end = 0
        n = len(nums)
        for i in range(n):
            cur_far = max(cur_far, i+nums[i])
            if i == cur_end:
                ans+=1
                cur_end = cur_far
        return ans

        '''

        cur_far, cur_end = 0, 0
        ans = 0
        n = len(nums)
        for i in range(n-1):
            cur_far = max(cur_far, i+nums[i])
            if i == cur_end:
                ans+=1
                cur_end = cur_far
        return ans





        # far = 0
        # end = 0
        # steps = 0
        # for i in range(len(nums)):
        #     far = max(far, i+nums[i])
        #     if i >= len(nums)-1:
        #         break
        #     if i == end:
        #         end = far
        #         steps +=1
        #         far = 0
        # return steps
        

        