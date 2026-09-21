class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        '''

        '''

        hold = float("-inf")
        sold = 0
        rest = 0

        for price in prices:
            previous_hold = hold
            previous_sold = sold
            previous_rest = rest

            hold = max(previous_hold, previous_rest-price)
            sold = previous_hold + price
            rest = max(previous_rest, previous_sold)
        return max(sold, rest)

        # '''
        # prices[i]

        # max profit

        # trasaction - 1 buyt and 1 sell


        # buy sell colldown buy

        # 2,3,2,2,1,5. return 5
        # input empty return 0

        # 2,3,1,6
        # return 5

        # buy, sell, skip, colldown

        # dp(i, holding, cooldown)
        # max profit we can acheive ith day with holding and cooldown state
        # @cache
        # def dp :

        #     base case
        #         i == len(prices):
        #             return 0
                
        #         if cooldown:
        #             return dp(i, holding, False)
                
        #         // do something (buy or sell) or skip

        #         result = 0

        #         result = dp(i+1, holding, cooldown)

        #         if holding:
        #             result = max(result, price[i]+dp(i+1, False, True))
        #         else:
        #             result = max(result, -price[i]+dp(i+1, True, False))
        #         return result
        # return dp(0, False, Fasle)

        # Time complexity O(n)
        # Space compexity O(n)
        # resursion(n)
        # '''
        # @cache
        # def dp(i, holding, cooldown):
        #     if i == n:
        #         return 0 if not holding else float("-inf")

        #     if cooldown:
        #         return dp(i+1, holding, False)

        #     #skip
        #     result = dp(i+1, holding, cooldown)

        #     if holding: # sell
        #         result = max(result, prices[i] + dp(i+1, False, True))
        #     else:
        #         result = max(result, -prices[i] + dp(i+1, True, False))

        #     return result




        # n = len(prices)
        # return dp(0, False, False)

        # # n= len(prices)
        # # dp = defaultdict(int)

        
        # # for i in range(n-1,-1,-1):
            
        # #     if i+1 == n:
        # #         result = 0
        # #     else:
        # #         dp[(i+1,)]




        # hold = float("-inf")
        # sold = float("-inf")
        # rest = 0


        # for price in prices:

        #     #
        #     previous_hold = hold
        #     previous_sold = sold
        #     previous_rest = rest


        #     hold = max(previous_hold, previous_rest-price)

        #     sold = previous_hold+price

        #     rest = max(previous_rest, previous_sold)
        # return max(sold, rest)





























        # # '''
        # # prices
        # # buy  sell 1cool off 
        # # dynamic

        # # i, buy, sell cool
        # # '''
        # # for i in range(len(prices)):
        # #     hold = float("-inf")
        # #     sold = 0
        # #     rest = 0

        # #     for price in prices:
        # #         prev_hold = hold
        # #         prev_sold = sold
        # #         prev_rest = rest

        # #         hold = max(prev_hold, prev_rest - price)
        # #         sold = prev_hold + price
        # #         rest = max(prev_rest, prev_sold)

        # #     return max(sold, rest)


        