class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
#         dp
        # def dp(i):
        #     if i==0:
        #         return 0
        #     if i==1:
        #         return 0
        #     if i in mem:
        #         return mem[i]
        #     mem[i] = min(dp(i-2)+cost[i-2], dp(i-1) + cost[i-1])
        #     return mem[i]
        
        # mem = {}
        # return dp(len(cost))

        if len(cost) == 1:
            return cost[0]
        if len(cost) == 2:
            return min(cost[0],cost[1])
        # res = [0]* (len(cost)+1)
        back_two = 0
        back_one = 0
        for i in range(2,len(cost)+1):
            present = min(back_two + cost[i-2], back_one + cost[i-1])
            back_two,back_one = back_one, present

        return present

        