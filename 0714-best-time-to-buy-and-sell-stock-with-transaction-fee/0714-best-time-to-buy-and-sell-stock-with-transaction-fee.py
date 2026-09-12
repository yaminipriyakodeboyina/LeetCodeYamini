class Solution:
    def maxProfit(self, prices: List[int], fee: int) -> int:


        '''
        prices[i]

        fee after buy and sell

        dp(i, holding)
        transction get the result

        hold = -inf
        profit
        trasac

        for price in prices
            hold = max(previous_hold, previous_rest-prices[i])
            sold = previos_hold+prices[i]-trasaction fee

        '''


        hold = float("-inf")

        profit= 0

        for price in prices:

            previous_hold = hold
            previous_profit = profit

            hold = max(previous_hold, previous_profit-price)
            profit = max(previous_profit, previous_hold+price-fee)
        return profit


















        
        # hold = -prices[0]

        # cash = 0

        # for price in prices:

        #     prev_hold = hold
        #     prev_cash = cash

        #     hold = max(prev_hold, prev_cash-price)
        #     cash = max(prev_cash, prev_hold+price-fee)
        # return cash