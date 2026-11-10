class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:

        '''
        dp[n+1]

        dp[0]=0

        for i in range n+!:
        for j in o to i
            if it cists less taje it 


        time complexity O(n)


        '''
        


        # dp = [float("inf")]*(n+1)
        # dp[0] = 0
        # for j in range(1,n+1):
        #     for i in range(max(0, j-3),j):
        #         dp[j] = min(dp[j], dp[i]+ costs[j-1]+ (j-i)**2)
        # return dp[n]



        a,b,c = 0,0,0

        for i in range(1,n+1):
            t = min(a+costs[i-1]+9, b+costs[i-1]+4, c+costs[i-1]+1)
            a= b
            b=c
            c=t
        
        return c