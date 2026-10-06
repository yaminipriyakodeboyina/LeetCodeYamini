class Solution:
    def canPartition(self, nums: List[int]) -> bool:

        '''
        nums
        [] []

        sum(nums) //2
        len(nums)//2
        dp(i, sum):
            if sun == target sum:
                return True
            if i==len(nums) or sum > targert:
                return False
            #take
            dp(i+1, sum+nums[i])
            #skip
            dp(i+1, sum)
        '''


        '''
        total = sum(nums)

        if total %2 !=n 0:
            return False

        target = tota//2

        dp(i, sum) will give you summacheived so far

        base case:
            if sum == target:
                return True
            elif sum > target:
                return False
            else i == len(nums):
                return False

            return dp(i+1, sum-nums[i]) || dp(i+1, sum)

        time complexity  total*n
        space complexity n*sum
        '''


        total = sum(nums)

        if total %2 != 0:
            return False
        
        target = total // 2
        @cache
        def dp(i, total_sum):

            if total_sum == target:
                return True
            elif total_sum > target or i == len(nums):
                return False

            return dp(i+1, total_sum+nums[i]) or dp(i+1, total_sum)

        return dp(0, 0)













        # '''
        # s = sum(nums)//2

        # dp(0, s)
        #     if s ==0:
        #         return True
        #     elif 
        #         i == n:
        #             return False
        #     return dp(1,s- nums[i]) or dp(1, s)



        # '''
        # total = sum(nums)
        # if total %2 != 0:
        #     return False

        # s = total//2
        # @cache
        # def dp(i, s):
        #     if s == 0:
        #         return True
        #     elif i == len(nums):
        #         return False

        #     return dp(i+1, s-nums[i]) or dp(i+1, s)
        # return dp(0, s)






        # # '''
        # # 3,1,4,7,5- 
        # # no need to be contiguous

        # # two subsets
        # # pick the nuber 1st subaaray or 2nd

        # # bactracking algorithm

        # # O(2^n)
        # # to make it optimized: use memo

        # # total and check %2 != 0 return False
        # # we need find half_sum which is target

        # # do bacjtracking to find the subset sum  = target
        
        # # base case 
        # #     did we reach the target sum
        # #         return True
        # #     exhast values in the array return False

        # # iterate over 0 - len(nums):
        # # pick it if within sum or skip it
        # # bitmask
        # # bactrack to previous by substracting and undo the bit in bitmask
        # # return True false


        # # curr_sum    i       visited
        # #     4       

        # # '''

        # # # @cache
        # # # def backtracking(i, curr_sum):
            
        # # #     if curr_sum == target:
        # # #         return True

        # # #     if i == len(nums) or curr_sum>target:
        # # #         return False


        # # #     for j in range(i, len(nums)):
        # # #         return (backtracking(j+1, curr_sum + nums[j]) or backtracking(j+1, curr_sum))
            
        # # # total_sum = sum(nums)
        # # # if total_sum %2 != 0:
        # # #     return False
        # # # target = total_sum //2
        # # # return backtracking(0,0)


        # # @cache
        # # def backtracking(i, curr_sum):
            
        # #     if curr_sum == target:
        # #         return True

        # #     if i == len(nums) or curr_sum>=target:
        # #         return False


            
        # #     return (backtracking(i+1, curr_sum + nums[i]) or backtracking(i+1, curr_sum))
            
        # # total_sum = sum(nums)
        # # if total_sum %2 != 0:
        # #     return False
        # # target = total_sum //2
        # # return backtracking(0,0)



        # # # @cache
        # # # def backtracking(i, curr_sum,bitmask):

        # # #     if curr_sum == target:
        # # #         return True

        # # #     if i == len(nums) and curr_sum<target:
        # # #         return False


        # # #     for j in range(i, len(nums)):
        # # #         if bitmask & 1<<j == 0:
        # # #             if curr_sum + nums[j] <= target:
        # # #                 bitmask = bitmask | (1<<j)
        # # #                 if backtracking(i+1, curr_sum + nums[j],bitmask):
        # # #                     return True  
        # # #                 bitmask = bitmask ^ 1<<j
        # # #     return False

        # # # total_sum = sum(nums)
        # # # if total_sum %2 != 0:
        # # #     return False
        # # # target = total_sum //2
        # # # bitmask = 0
        # # # return backtracking(0,0,bitmask)

        















        # # # # '''
        # # # # recursion using memo 
        # # # # '''
        # # # # @cache
        # # # # def dfs(i, target_left):
        # # # #     if target_left == 0:
        # # # #         return True
        # # # #     elif target_left < 0 or i >= len(nums):
        # # # #         return False

        # # # #     # take and discard from subset

        # # # #     return dfs(i+1, target_left-nums[i]) or dfs(i+1, target_left)

        
        # # # # total = sum(nums)

        # # # # if total %2 != 0:
        # # # #     return False
        
        # # # # target = total // 2

        # # # # return dfs(0, target)

        # # # # # TC O(target*n) SC O(target*n)

        # # # '''
        # # # dp = []

        # # # [0,1,2,]
        # # # j-num>=0
        # # # dp[j]  =  dp[j-num] or dp[j]
        # # # return dp[target]

        # # # '''

        # # # total = sum(nums)
        # # # if total %2 != 0: 
        # # #     return False
        
        # # # target = total // 2 
                                   
        # # # dp = [False]*(target+1) 
        # # # dp[0] = True

        # # # for num in nums:

        # # #     for j in range(target,num-1,-1): # 5
        # # #         dp[j] = dp[j] or dp[j-num] 
        # # # return dp[target]

        # # # #TC O(n*target) SC(target)


       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
        # # # # total = sum(nums)

        # # # # if total % 2 != 0:
        # # # #     return False
        # # # # target = total //2
        # # # # n = len(nums) # 3               0   1    2      3   4
        # # # # dp_prev = [False]*(target+1) # True True True True True
        # # # # dp_prev[0] = True
            
        # # # # for i in range(1,n+1):
        # # # #     num = nums[i-1]
        # # # #     for j in range(target, num-1,-1):
        # # # #         if j-num >= 0:
        # # # #             # dp[i][j] = dp[i][j] or dp[i-1][j-num]
        # # # #             dp_prev[j] = dp_prev[j] or dp_prev[j-num]

        # # # # return dp_prev[target]
