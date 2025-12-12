class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
#         dp
        def dp(i):
            if i==0:
                return 0
            if i==1:
                return 0
            if i in mem:
                return mem[i]
            mem[i] = min(dp(i-2)+cost[i-2], dp(i-1) + cost[i-1])
            return mem[i]
        
        mem = {}
        return dp(len(cost))
        