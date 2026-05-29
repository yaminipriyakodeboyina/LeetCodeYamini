class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        '''
        step0 = 0
        step1 = 0

        step2 = step0+cost[0] || step1+cost[1]
        step3 = step1+cost[1] || step2+cost[2] 
        '''

        '''
        pay the cost and then climb

        step0 = 10
        step1 = 15

        for i in range(2,n): #  20
            step2 = min(step1, step0)+ cost[i] # 10+20
            step0 = step1 # 15
            step1 = step2 # 30
        return min(step1, step0) # 15
        '''

        step0 = cost[0]
        step1 = cost[1]
        n = len(cost)
        for i in range(2,n): #  20
            step2 = min(step1, step0)+ cost[i] # 10+20
            step0 = step1 # 15
            step1 = step2 # 30
        return min(step1, step0) # 15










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
        n = len(cost) 
        if n == 1:
            return cost[0]
        if n == 2:
            return min(cost[0],cost[1])
        back_two = 0
        back_one = 0
        for i in range(2,n+1):
            present = min(back_two + cost[i-2], back_one + cost[i-1])
            back_two,back_one = back_one, present
        return present

        