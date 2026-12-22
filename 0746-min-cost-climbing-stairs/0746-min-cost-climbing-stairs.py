class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:




        two_back = 0
        one_back = 0
        n = len(cost)

        for i in range(2, n+1):
            
            two_back, one_back = one_back, min(two_back+cost[i-2], one_back+cost[i-1])

        return one_back
        