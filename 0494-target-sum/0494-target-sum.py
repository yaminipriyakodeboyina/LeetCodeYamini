class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:



        '''
        total = sum(nums)
        not -total <= target <= total:
            return 0
            


        dp(i, total) < will bi i we accumulated total

        dp(i):
        if i == len(nums):
            return 1 if total == target else 0

        dp(i+1, total+nums[i]) + dp(i+1, total-nums[i])


        time complexity O(n* totalsum)
        sapce O(n* totalsum)
        '''

        total_sum = sum(nums)

        if not -total_sum <= target <= total_sum:
            return 0

        @cache
        def dp(i, remaining):
            if i == len(nums):
                return 1 if remaining == 0 else 0

            return dp(i+1, remaining-nums[i]) + dp(i+1, remaining+nums[i])

        return dp(0, target)

        
        '''
        # target
        
        # dp(i, sum):

        # if i == len(nums):
        #     return 1 if  sum == 0 else 0

            

        # return dp(i+1, sum-nums[i]) + dp(i+1, sum+nums[i])

        # dp(0,0)


        # '''



        # '''
        #     +,-
        #     count the no of expression that can lead to target

        #     are there repitions
        #     return 0
        #     can 0, positive negative

        #     [2, 1]
        #     +,+
        #     -,+
        #     -,-
        #     +,-
        #     total_sum = target

        #     brute force O(2^n)

        #     bactracking will do
        #     @cache
        #     def bactracking(i, curr_sum)
        #     base case
        #     target == currsum and i == len(nums)
        #     return 1
        #     i== len(nums):
        #         return 0
            
        #     count = bactracking(curr_sum+nums[i], i+1)
        #     count += bactracking(curr_sum-nums[i], i+1)
        #     return count

        #     O(n)*target memo

        # '''
        # @cache
        # def backtracking(i, cur_sum):
        #     if target == cur_sum  and i == len(nums): # 3 == 0 and 0 == 3
        #         return 1

        #     if target != cur_sum and i == len(nums): # 3 != 0 and 0 == 2
        #         return 0

        #     # 2 choices
        #     count = 0 
        #     count += backtracking(i+1, cur_sum+nums[i])
        #     count += backtracking(i+1, cur_sum-nums[i])

        #     return count
            
        # return backtracking(0, 0)


        # '''
        # [1,2] length -2
        # target : 3
        # 1
        # 1+2
        # index       cur_sum        count        call      
        # 0               0           0           bactracking(0,0) -> 1
        # 1               1                       bactracking(1,1) count = 1, bactracking(1,-1). count = 0. -> return 1
        # 2               3           1            backtracking(2, 3) return 1  backtracking(2, -1) returns 0 -> return 1

        #                                         bactracking(2,1) return 0  bactracking(2,-3) return 0 

        #                 (i, cur_sum)
        #                 (0,0)1+0 = 1
        #         (1,1)1                  (1,-1)0+0 = 0

        # (2,3)=1         (2,-1)=0          (2,1)0       (2,-3)0
        

        # '''
























        # # '''
        # # bactracking recursion
        # # '''
        # # @cache
        # # def dfs(i, target_left):
        # #     if target_left == 0 and i >= len(nums):
        # #         return 1
        # #     elif i >= len(nums):
        # #         return 0
            
        # #     return dfs(i+1, target_left - nums[i]) + dfs(i+1, target_left + nums[i])
        # # return dfs(0, target)

        # # # s = sum(nums) since target can be -S to S 2s+1
        # # # TC O(s*n) SC O(s*n)



        # # dp = {}

        # # dp[0] = 1

        # # for num in nums:
        # #     newdp = defaultdict(int)
        # #     for key, count in dp.items():
        # #         newdp[key-num] += count
        # #         newdp[key+num] +=  count

        # #     dp = newdp
        # # return dp[target]




        # # # '''
        # # # def recursion(target, i):
        # # #     if target == 0 and i == len(nums):
        # # #         return True
        # # #     elif i == len(nums):
        # # #         return False

        # # #     return recursion(target+nums[i], i+1) or recursion(target-nums[i], i+1)
        # # # '''

        # # # # @cache
        # # # # def recursion(target_left, i):
        # # # #     if target_left == 0 and i == len(nums):
        # # # #         return 1
        # # # #     elif i == len(nums):
        # # # #         return 0

        # # # #     return recursion(target_left+nums[i], i+1) + recursion(target_left-nums[i], i+1)
        
        # # # # return recursion(target,0)

        # # # #TC (target*n) SC O(target*n)) memo


        # # # prev = [0] * (target+1)
        # # # n = len(nums)
        
        # # # for i in range(n):
        # # #     num= nums[i]
        # # #     curr = prev[:]
        # # #     for j in range(1, target+1):
        # # #         if j-num>=0:
        # # #             curr[j] = prev[j-num]
        # # #         if j+num < target+1:
        # # #             curr[j] += prev[j+num]
        # # #     prev = curr
        # # # return prev[-1]

        # # # # TC O(target*n) SC O(target)
        
        
