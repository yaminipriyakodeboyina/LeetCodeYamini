class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:


        '''


        [0]* amount+1

        iterate i in llen(dp):
            iterate on coins:
                i=coin>=0:
                    dp[i] = min(dp[i], dp[i-coin] + coin)

        return dp[aount-1]

        '''


        dp = [float("inf")]*(amount+1)
        dp[0] = 0
        for i in range(amount+1):
            for coin in coins:
                if i-coin >=0:
                    dp[i] = min(dp[i], dp[i-coin]+1)
        return dp[amount] if dp[amount] != float("inf") else -1
        '''

        coins integer array -> positive numbers
        amount -> positive

        fewest no of coins  -> amount

        if not possible return -1

        coins empty, amount =0 return 0, amount > 0 return -1

        Brute force approach
        O(2^n)
        1
        2
        3
        4
        5
        10

        Dynamic programing

        amount
        dp[0] = 0
        
        iterate over the each number to amount:
            for coin in coin:
                dp[n]= min(dp[n- coin]+1, dp[n])
        return dp[amount]

        TC O(amount*n) SC O(amount)
        '''

        
        dp = [float("inf")] * (amount+1)
        dp[0]=0

        for i in range(1,amount+1):
            for coin in coins:
                if i-coin >= 0:
                    dp[i] = min(dp[i-coin]+1,dp[i])
        return dp[amount] if dp[amount] != float("inf") else -1

        




        












        '''
        dp = [float("inf")]* (amount+1)
        dp[0] = 0
        for i in range(1, amount+1):
            for coin in coins:
                dp[i] = min(dp[i], dp[i-coin]+1)
        return dp[amount]
        RBOCETT
        # '''
        # if amount == 0: 
        #     return 0
        # dp = [float("inf")] * (amount+1) # [0,1, 1, 3.1.11]
        # dp[0] = 0
        # for i in range(1, amount+1):
        #     for coin in coins: # [1,2,5]
        #         x = i - coin # 
        #         if x >=0:
        #             dp[i] = min(dp[i], dp[i-coin]+1)
        # return dp[amount] if dp[amount] != float("inf") else -1

        # # TC O(amount*c) SC O(anount)
       



        
        # # dp = [float("inf")] * (amount+1)
        
        # # dp[0] = 0
        
        # # for i in range(1, amount+1):
        # #     for coin in coins:
        # #         if i>=coin:
        # #             dp[i] = min(dp[i], dp[i- coin] + 1)
        # # return dp[amount] if dp[amount] != float("inf") else -1
        
        