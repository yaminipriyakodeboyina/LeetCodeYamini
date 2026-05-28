class Solution:
    def climbStairs(self, n: int) -> int: # REBOCTT
        '''
        step2+step1
        if n == 1:
            return 1
        step1 = 1
        step2 = 2
        for i in range(3, n+1):
            step3 = step2 + step1
            step1 = step2
            step2 = step3
        return step2



        '''
        if n == 0:
            return 0
        if n == 1: # n == 3
            return 1
        step1 = 1 # 1
        step2 = 2 # 2
        for i in range(3, n+1): # 3,4
            step3 = step2 + step1 # 1+2 = 3
            step1 = step2 # 2
            step2 = step3 # 3
        return step2 # 3


















        # dp1 = 1
        # dp2 = 2
        # if n == 1:
        #     return dp1
        # for i in range(2, n):
        #     dp3 = dp1 +dp2
        #     dp1 = dp2
        #     dp2 = dp3
        # return dp2








#     dp
#       dp(i) = dp(i-1) + dp(i-2)
        # def dp(i):
        #     if i==0:
        #         return 1
        #     if i==1:
        #         return 2
        #     if i in mem:
        #         return mem[i]
        #     mem[i] = dp(i-1) + dp(i-2)
        #     return mem[i]
        # mem = {}
        # return dp(n-1)