class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        # @cache
        # def dp(i, holding, transaction_left):
        #     if  i == n or transaction_left == 0:
        #         return 0 if not holding else float("-inf")

        #     skip = dp(i+1, holding, transaction_left)

        #     if holding:
        #         sell = dp(i+1, False, transaction_left-1)+prices[i]
        #         return max(sell, skip)

        #     buy = dp(i+1, True, transaction_left) - prices[i]

        #     return max(skip, buy)


        # n = len(prices)
        # return dp(0, False, 2)


        # n = len(prices)
        # buy1 = float("-inf")
        # sell1 = 0
        # buy2 = float("-inf")
        # sell2 = 0
        
        # for i in range(n):

        #     buy1 = max(buy1, -prices[i])
        #     sell1 = max(sell1, buy1+prices[i])
        #     buy2 = max(buy2, sell1-prices[i])
        #     sell2 = max(sell2, buy2+prices[i])
        # return sell2


        n = len(prices)
        buy1 = float("-inf")
        sell1 = 0
        buy2 = float("-inf")
        sell2 = 0

        for i in range(n):
            buy1 = max(buy1, -prices[i])
            sell1 = max(sell1, buy1+prices[i])
            buy2 = max(buy2, sell1-prices[i])
            sell2 = max(sell2, buy2+prices[i])
        return sell2


        