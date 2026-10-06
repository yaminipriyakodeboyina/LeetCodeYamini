class Solution:
    def maxProfit(self, k: int, prices: List[int]) -> int:

        '''

        buy = float(-"inf")
        sell = 0
        buy_2  = float("-inf")
        sell_2 = 0

        buy = max(buy, -price)
        sell = max(sell, buy+price)
        buy_2 = max(buy_2, )

        kth time 

        max()

        2,3,3,4,2,6

        3

        profit = 

        # '''
        # buy = [float("-inf")]*k
        # sell  = [0]*k

        # n = len(prices)
        # for i in range(n):

        #     buy[0] = max(buy[0], -prices[i])
        #     sell[0] = max(sell[0], buy[0]+prices[i])
        #     for j in range(1,k):
        #         buy[j] = max(buy[j], sell[j-1]-prices[i])
        #         sell[j] = max(sell[j], buy[j]+prices[i])
        # return sell[k-1]

        '''
        2,1,3

        3

        i   price         buy                    sell               
                        [-inf, -inf,-inf]         [0,0,0]   
        0   2           [-2,-2,-2]                [0,0,0]
        1   1           [-1, ]                    []



        '''

        '''
        buy1 = max(buy1,-price[i])
        proft1 = max(profit1, buy1+price[i])
        buy2 = max(buy2, profit1-price[i])
        profit2 = max(profit2, buy2+price[i])
        '''


        # n = len(prices)

        # buy = [float("-inf")]*k
        # profit = [0]*k

        # for i in range(n):

        #     for j in range(k):
        #         if j ==0:
        #             buy[0] = max(buy[0], -prices[i])
        #         else:
        #             buy[j] = max(buy[j], profit[j-1] - prices[i])

        #         profit[j] = max(profit[j], buy[j]+prices[i])
        # return profit[k-1]
                

        n = len(prices)

        buy = [float("-inf")]*k
        profit = [0]*k

        for i in range(n):
            for j in range(k):
                if j == 0:
                    buy[0] = max(buy[0], -prices[i])
                else:
                    buy[j] = max(buy[j], profit[j-1]-prices[i])
                profit[j] = max(profit[j], buy[j]+prices[i])
        return profit[k-1]

























        # if not prices:
        #     return 0

        # buy = [-float("inf")] * (k + 1)
        # sell = [0] * (k + 1)

        # for price in prices:
        #     for t in range(1, k + 1):
        #         buy[t] = max(buy[t], sell[t - 1] - price)
        #         sell[t] = max(sell[t], buy[t] + price)

        # return sell[k]