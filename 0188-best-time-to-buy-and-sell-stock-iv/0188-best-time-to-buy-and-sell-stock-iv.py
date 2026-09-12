class Solution:
    def maxProfit(self, k: int, prices: List[int]) -> int:

        '''

        kth time 

        max()

        2,3,3,4,2,6

        3

        profit = 

        '''
        buy = [float("-inf")]*k
        sell  = [0]*k

        n = len(prices)
        for i in range(n):

            buy[0] = max(buy[0], -prices[i])
            sell[0] = max(sell[0], buy[0]+prices[i])
            for j in range(1,k):
                buy[j] = max(buy[j], sell[j-1]-prices[i])
                sell[j] = max(sell[j], buy[j]+prices[i])
        return sell[k-1]

        '''
        2,1,3

        3

        i   price         buy                    sell               
                        [-inf, -inf,-inf]         [0,0,0]   
        0   2           [-2,-2,-2]                [0,0,0]
        1   1           [-1, ]                    []



        '''


























        # if not prices:
        #     return 0

        # buy = [-float("inf")] * (k + 1)
        # sell = [0] * (k + 1)

        # for price in prices:
        #     for t in range(1, k + 1):
        #         buy[t] = max(buy[t], sell[t - 1] - price)
        #         sell[t] = max(sell[t], buy[t] + price)

        # return sell[k]