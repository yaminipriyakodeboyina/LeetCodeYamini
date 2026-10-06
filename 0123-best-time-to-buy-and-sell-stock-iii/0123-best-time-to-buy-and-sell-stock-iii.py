class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        hold1 = float("-inf")
        sold1 = 0
        hold2= float("-inf")
        sold2= 0

        for price in prices:

            hold1 = max(hold1, -price)
            sold1 = max(sold1, hold1+price)
            hold2 = max(hold2, sold1-price)
            sold2 = max(sold2, hold2+price)
        return sold2

        '''



        atmost 2 transactions

        3   5   2   7
        

        2       sellbuy sell


        def dp(i, holding, trasaction_left):
            if trasaction_left == 0:
                return 0
            if trasaction_left > 0 and i == len(prices):
                return float("-inf")

            result = 0
            # make the trasaction
            if holding:

                result = max(prices[i]+dp(i+1, False, trasaction_left-1), dp(i+1, True, trasaction_left))
            else:
                result = max(-prices[i]+dp(i+1, True, trasaction_left), dp(i+1, False, trasaction_left))

            return result

            



        dp(i, holding,trasaction_left)
        dp(0, False, 2)
        # '''

        # @cache
        # def dp(i, holding, transaction_left):
        #     if i == len(prices) or transaction_left == 0:
        #         return 0 if not holding else float("-inf")


        #     result = 0

        #     if holding:
        #         result = max(prices[i] + dp(i+1, False, transaction_left-1), dp(i+1, True, transaction_left))

        #     else:
        #         result = max(-prices[i] + dp(i+1, True, transaction_left), dp(i+1, False, transaction_left))
        #     return result

        # return dp(0, False, 2)












        
        # # @cache
        # # def dp(i, holding, transaction_left):
        # #     if  i == n or transaction_left == 0:
        # #         return 0 if not holding else float("-inf")

        # #     skip = dp(i+1, holding, transaction_left)

        # #     if holding:
        # #         sell = dp(i+1, False, transaction_left-1)+prices[i]
        # #         return max(sell, skip)

        # #     buy = dp(i+1, True, transaction_left) - prices[i]

        # #     return max(skip, buy)


        # # n = len(prices)
        # # return dp(0, False, 2)


        # # n = len(prices)
        # # buy1 = float("-inf")
        # # sell1 = 0
        # # buy2 = float("-inf")
        # # sell2 = 0
        
        # # for i in range(n):

        # #     buy1 = max(buy1, -prices[i])
        # #     sell1 = max(sell1, buy1+prices[i])
        # #     buy2 = max(buy2, sell1-prices[i])
        # #     sell2 = max(sell2, buy2+prices[i])
        # # return sell2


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

        cost1, cost2 = float("-inf"), float("-inf")

        profit1, profit2 = 0,0

        for i in range(n):

            cost1 = max(cost1, -prices[i])
            profit1 = max(profit1, cost1+prices[i])
            cost2 = max(cost2, profit1-prices[i])
            profit2 = max(profit2, cost2+prices[i])

        return profit2


        