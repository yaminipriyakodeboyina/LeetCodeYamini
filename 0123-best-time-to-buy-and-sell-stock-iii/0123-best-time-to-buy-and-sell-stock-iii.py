class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        @cache
        def dp(i, holding, transaction_left):
            if  i == n or transaction_left == 0:
                return 0 if not holding else float("-inf")

            skip = dp(i+1, holding, transaction_left)

            if holding:
                sell = dp(i+1, False, transaction_left-1)+prices[i]
                return max(sell, skip)

            buy = dp(i+1, True, transaction_left) - prices[i]

            return max(skip, buy)


        n = len(prices)
        return dp(0, False, 2)