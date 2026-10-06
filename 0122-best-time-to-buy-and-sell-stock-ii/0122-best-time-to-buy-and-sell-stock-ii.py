class Solution:
    def maxProfit(self, prices: List[int]) -> int:


        '''

        '''

        buy = float("inf")

        profit = 0

        for price in prices:
            if price < buy:
                buy = price
            else:
                profit += price-buy
                buy = price
        return profit

        '''
        1 share 

        buy the stock

        iterate over the nums:
            if buy < nums[i]:
                sell
                buy
            else:
                buy= nums[i]


        '''

        # buy = prices[0]
        # profit = 0

        # for i in range(len(prices)):
        #     if buy < prices[i]:
        #         profit += prices[i]-buy
        #     buy= prices[i]
        # return profit


        buy = float("inf")
        profit = 0

        for price in prices:
            
            if buy < price:
                profit += price-buy
            buy = price 
        return profit
        
        



        # # @cache
        # # def backtracking(i, profit, bought):
        # #     nonlocal result
        # #     if i == len(prices):
        # #         result = max(profit, result)
        # #         return
            
        # #     if bought:
        # #         backtracking(i+1, profit+prices[i], False)
        # #         backtracking(i+1, profit, True)
        # #     else:
        # #         backtracking(i+1, profit-prices[i], True)
        # #         backtracking(i+1, profit, False)

        # # result = 0
        # # backtracking(0,0,False)
        # # return result


        # buy = prices[0]
        # result = 0
        # for i in range(len(prices)):
        #     if buy > prices[i]:
        #         buy = prices[i]
        #     else:
        #         result += prices[i] - buy
        #         buy = prices[i]
        # return result





        # # profit = 0

        # # for i in range(1, len(prices)):
        # #     if prices[i] - prices[i-1] > 0:
        # #         profit += prices[i] - prices[i-1]
        # # return profit