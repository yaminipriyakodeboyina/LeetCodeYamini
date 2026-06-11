class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        # '''
        # recursion using memo 
        # '''
        # @cache
        # def dfs(i, target_left):
        #     if target_left == 0:
        #         return True
        #     elif target_left < 0 or i >= len(nums):
        #         return False

        #     # take and discard from subset

        #     return dfs(i+1, target_left-nums[i]) or dfs(i+1, target_left)

        
        # total = sum(nums)

        # if total %2 != 0:
        #     return False
        
        # target = total // 2

        # return dfs(0, target)

        # # TC O(target*n) SC O(target*n)

        '''
        dp = []

        [0,1,2,]
        j-num>=0
        dp[j]  =  dp[j-num] or dp[j]
        return dp[target]

        '''

        total = sum(nums)
        if total %2 != 0: 
            return False
        
        target = total // 2 
                                   
        dp = [False]*(target+1) 
        dp[0] = True

        for num in nums:

            for j in range(len(dp)-1,-1,-1): # 5

                if j-num >= 0: # 
                    dp[j] = dp[j] or dp[j-num] 
        return dp[target]


       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
        # total = sum(nums)

        # if total % 2 != 0:
        #     return False
        # target = total //2
        # n = len(nums) # 3               0   1    2      3   4
        # dp_prev = [False]*(target+1) # True True True True True
        # dp_prev[0] = True
            
        # for i in range(1,n+1):
        #     num = nums[i-1]
        #     for j in range(target, num-1,-1):
        #         if j-num >= 0:
        #             # dp[i][j] = dp[i][j] or dp[i-1][j-num]
        #             dp_prev[j] = dp_prev[j] or dp_prev[j-num]

        # return dp_prev[target]
