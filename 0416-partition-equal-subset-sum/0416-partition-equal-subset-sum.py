class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)

        if total % 2 != 0:
            return False
        target = total //2
        n = len(nums) # 3               0   1    2      3   4
        dp_prev = [False]*(target+1) # True True True True True
        dp_prev[0] = True
            
        for i in range(1,n+1):
            num = nums[i-1]
            for j in range(target, num-1,-1):
                if j-num >= 0:
                    # dp[i][j] = dp[i][j] or dp[i-1][j-num]
                    dp_prev[j] = dp_prev[j] or dp_prev[j-num]

        return dp_prev[target]
