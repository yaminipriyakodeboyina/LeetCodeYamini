class Solution:
    def jump(self, nums: List[int]) -> int:



        '''
        cur_end
        c_rathestv= maxfarhest, i+nums[i]()
        i== cur_end:
            jump+=1
            cur_end = farthest

        '''

        cur_end = 0
        cur_far = 0
        n = len(nums)
        jumps = 0
        
        for i in range(n-1):
            cur_far = max(cur_far, nums[i]+i)

            if i == cur_end:
                jumps+=1
                cur_end = cur_far
        return jumps




        '''
        farthest = 0
        nump =0
        iterat eover the nums:
            if farthest == i:
                jump+=1
            farthest = max(farthest, nuns[i]+i)
        TC O(n)
        sc O(1)
            
        '''

        # if len(nums)==1:
        #     return 0
        # farthest = 0

        # jump = 0
        # n = len(nums)

        # for i in range(n):
        #     if i == farthest:
        #         jump += 1
        #     farthest = max(farthest, nums[i]+i)
        # return jump

        # '''
        # 1,2,2,3
        # '''
















    #     '''

    #     nums
    #     2, 3, 1, 1,4
    #     0. 1

    #     dynamic programmming

    #     cur_far, cur_end = 0
    #     n = len(nums)
    #     for i in range(n):
    #         cur_far = max(cur_far, i+nums[i])
    #         if i == cur_end:
    #             ans+=1
    #             cur_end = cur_far
    #     return ans

    #     '''

    #     # cur_far, cur_end = 0, 0
    #     # ans = 0
    #     # n = len(nums)
    #     # for i in range(n-1):
    #     #     cur_far = max(cur_far, i+nums[i])
    #     #     if i == cur_end:
    #     #         ans+=1
    #     #         cur_end = cur_far
    #     # return ans

    #     '''
    #     array that has
    #     main jumps to reach that index

    #     dp[0] = 0

    #     dp[i] = max(dp[i-1] + dp[])

    #     2,3,1,1,0
    #    ,0

    #     '''

    #     # def dp(i):
    #     #     if i >= len(nums)-1:
    #     #         return 0
            
    #     #     return nums[i] + 





    #     # far = 0
    #     # end = 0
    #     # steps = 0
    #     # for i in range(len(nums)):
    #     #     far = max(far, i+nums[i])
    #     #     if i >= len(nums)-1:
    #     #         break
    #     #     if i == end:
    #     #         end = far
    #     #         steps +=1
    #     #         far = 0
    #     # return 
        

    #     curr_end = 0
    #     curr_far = 0
    #     jumps = 0
    #     n = len(nums)
    #     for i in range(n-1):
    #         curr_far = max(curr_far, nums[i]+i)

    #         if curr_end == i:
    #             jumps += 1
    #             curr_end = curr_far
    #     return jumps


        




        

        