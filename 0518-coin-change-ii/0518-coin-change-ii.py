class Solution:
    def change(self, amount: int, coins: List[int]) -> int:

        '''
        no of combinations

        dp(i, sum) give no fo coins for sum so far

        dp(0, remaining)

        '''
        @cache
        def dp(i, remaining):
            
            if remaining == 0:
                return 1
            
            if (i == len(coins) and remaining > 0) or remaining < 0:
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
            
        