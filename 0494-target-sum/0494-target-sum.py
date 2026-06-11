class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:


        '''
        bactracking recursion
        '''
        @cache
        def dfs(i, target_left):
            if target_left == 0 and i >= len(nums):
                return 1
            elif i >= len(nums):
                return 0
            
            return dfs(i+1, target_left - nums[i]) + dfs(i+1, target_left + nums[i])
        return dfs(0, target)

        # s = sum(nums) since target can be -S to S 2s+1
        # TC O(s*n) SC O(s*n)



        dp = {}

        dp[0] = 1

        for num in nums:
            newdp = defaultdict(int)
            for key, count in dp.items():
                newdp[key-num] += count
                newdp[key+num] +=  count

            dp = newdp
        return dp[target]




        # '''
        # def recursion(target, i):
        #     if target == 0 and i == len(nums):
        #         return True
        #     elif i == len(nums):
        #         return False

        #     return recursion(target+nums[i], i+1) or recursion(target-nums[i], i+1)
        # '''

        # # @cache
        # # def recursion(target_left, i):
        # #     if target_left == 0 and i == len(nums):
        # #         return 1
        # #     elif i == len(nums):
        # #         return 0

        # #     return recursion(target_left+nums[i], i+1) + recursion(target_left-nums[i], i+1)
        
        # # return recursion(target,0)

        # #TC (target*n) SC O(target*n)) memo


        # prev = [0] * (target+1)
        # n = len(nums)
        
        # for i in range(n):
        #     num= nums[i]
        #     curr = prev[:]
        #     for j in range(1, target+1):
        #         if j-num>=0:
        #             curr[j] = prev[j-num]
        #         if j+num < target+1:
        #             curr[j] += prev[j+num]
        #     prev = curr
        # return prev[-1]

        # # TC O(target*n) SC O(target)
        
        
        