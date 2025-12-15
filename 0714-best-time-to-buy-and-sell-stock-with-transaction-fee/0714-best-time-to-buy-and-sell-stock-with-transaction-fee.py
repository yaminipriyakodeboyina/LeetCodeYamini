class Solution:
    def maxProfit(self, prices: List[int], fee: int) -> int:
        @cache
        def dp(i, holding):
            
            if i == len(prices):
                return 0
            
            skip = dp(i+1, holding)
            sell,buy=0,0
            if holding:
                sell = prices[i] + dp(i+1, False) - fee
            else:
                buy = -prices[i] + dp(i+1, True)
            
            return max(skip, buy, sell)
            
        return dp(0, False)
        