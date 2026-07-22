class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        # @cache
        # def backtracking(i, profit, bought):
        #     nonlocal result
        #     if i == len(prices):
        #         result = max(profit, result)
        #         return
            
        #     if bought:
        #         backtracking(i+1, profit+prices[i], False)
        #         backtracking(i+1, profit, True)
        #     else:
        #         backtracking(i+1, profit-prices[i], True)
        #         backtracking(i+1, profit, False)

        # result = 0
        # backtracking(0,0,False)
        # return result


        buy = prices[0]
        result = 0
        for i in range(len(prices)):
            if buy > prices[i]:
                buy = prices[i]
            else:
                result += prices[i] - buy
                buy = prices[i]
        return result





        # profit = 0

        # for i in range(1, len(prices)):
        #     if prices[i] - prices[i-1] > 0:
        #         profit += prices[i] - prices[i-1]
        # return profit