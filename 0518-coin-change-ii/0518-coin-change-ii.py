class Solution:
    def change(self, amount: int, coins: List[int]) -> int:

        '''
        no of combinations

        dp(i, sum) give no fo coins for sum so far

        dp(0, remaining)



        dp(i,remain)
            if reamaini == amount:
                return 1
            #pic
            dp(i, k+1)
            don't pic
            dp(i+1,k)

            for coin in coins:
                for amount in amounr
                    dp[amount] += dp[amount-coin]+1

        # '''
        @cache
        def dp(i, remaining):
            
            if remaining == 0:
                return 1
            
            if  (remaining < 0 or i == len(coins)) :
                return 0

            
            return dp(i, remaining - coins[i]) +  dp(i+1, remaining)

        return dp(0, amount)

        '''
        time compelxity 
        O(n*amount)
        space 
        recuresion O(sum)
        cache O(coins*sum) 
        total O(coins*sum) 
        '''


        '''
        amount
        coints

        dp[0] = 1

        for i in range(amount+1):
            for j in range(coins):
                dp[i] = d[j]+dp[j-coins[j]]

        1,2,5
        5

        0   1   2   3   4   5
        1   1   2   3

        1,2,1

        '''

        # dp = [0] * (amount+1)
        # dp[0] = 1

        # for coin in coins:
        #     for total in range(coin, amount+1):
        #         dp[total] += dp[total-coin]
        # return dp[amount]


        '''
        1,2,5

        0   1   2   3   4   5   
        1   1   2   2   3   4

        1, 5
        '''





















        # @cache
        # def bactracking(i, cur_sum):
        #     if cur_sum == amount:
        #         return 1
            
        #     if cur_sum > amount or i == len(coins):
        #         return 0
        #     count = 0

        #     count+=bactracking(i, cur_sum+coins[i])
        #     count+=bactracking(i+1, cur_sum)
        #     return count

        # return bactracking(0,0)

        # 1,2
        # 2

        # '''
        # de dp(sum, i):
        #     if sum == target:
        #         retirn1
        #     elif sum >= target or i== len()coins
        #         return 0

        #     result = dp(i, sum+nums[i]) + dp(i+1, sum)
        #     return result

        # dp(0,0)
        # '''
            
        