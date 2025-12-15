class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        @cache
        def dp(i, holding, cooldown):
            
            if i == len(prices):
                return 0
            if cooldown:
                return dp(i+1, holding, False)
            skip = dp(i+1, holding, cooldown)
            sell,buy=0,0
            if holding:
                sell = prices[i] + dp(i+1, False, True)
            else:
                buy = -prices[i] + dp(i+1, True, False)
            
            return max(skip, buy, sell)
            
        return dp(0, False, False)