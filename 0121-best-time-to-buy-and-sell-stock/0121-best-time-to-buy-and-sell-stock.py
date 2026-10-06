class Solution:
    def maxProfit(self, prices: List[int]) -> int:


        '''

        '''

        buy = float("inf")
        profit = 0

        for i in range(len(prices)):
            if buy > prices[i]:
                buy = prices[i]
            profit = max(profit, prices[i]-buy)
        return profit


        # ''''
        # buy the stock
        # sell the stock on next 
        # you need 

        # if lenth of prices = 0:
        #     return 0

        # buy_stockm sellstock=firstday

        # iieteartae over the numbers:
        #     if buy > nums[i]:
        #         buy = nums[i]
        #     else:
        #         profit max(profuit, nums[i]-but)
        # return the profit
        # ''''

        # if len(prices) == 0:
        #     return 0

        # buy = prices[0]
        # profit = 0

        # for i in range(1, len(prices)):
        #     if buy > prices[i]:
        #         buy = prices[i]
        #     else:
        #         profit = max(profit, prices[i] - buy)
        # return profit

        '''
        TC : O(n)

        sc: O(1)
        '''

        # '''
        # buy =. infinity 
        # sell
        # result 
        # iterate over the numbers:
        # if buy > nums[i]:
        #     buy = nums[i]
        # else:
        #     result = max(nums[i]-buy, result)
        # '''

        # buy = float("inf")
        # result = 0

        # for price in prices:
        #     if buy > price:
        #         buy = price
        #     else:
        #         result = max(result, price - buy)
        # return result








        # # '''

        # # 3,2,4,1

        # # b = 3
        # # s = 3

        # # b = 2
        # # s = 4

        # # 2
        

        # # '''


        # # buy_day = prices[0]
        # # result = float("-inf")
        # # for i in range(len(prices)):
        # #     if buy_day > prices[i]:
        # #         buy_day = prices[i]
        # #     else:
        # #         result = max(result, prices[i]-buy_day)
        # # return result








        # # # bday = prices[0]
        # # # sday = prices[0]
        # # # result = 0

        # # # for i in range(1,len(prices)):
        # # #     if prices[i] < bday:
        # # #         bday = prices[i]
        # # #     else:
        # # #         result = max(result, prices[i]-bday)
                
        # # # return result
            
















        # # # # buyDay = prices[0]
        # # # # sellDay = prices[0]
        # # # # maxProfit = 0
        # # # # for i in range(0, len(prices)):
        # # # #     if sellDay < prices[i]:
        # # # #         sellDay = prices[i]
        # # # #         maxProfit = max(maxProfit, sellDay - buyDay)
        # # # #     elif buyDay > prices[i]:
        # # # #         buyDay = prices[i]
        # # # #         sellDay = prices[i]
        # # # # return maxProfit
        # # # min_price = float("inf")
        # # # best = 0
        # # # for i in range(len(prices)):
        # # #     min_price = min(min_price, prices[i])
        # # #     best = max(best, prices[i]-min_price)
        # # # return best




        # # # bday=prices[0]
        # # # sday=prices[0]
        # # # maxpro=0
        # # # for i in range(1,len(prices)):
        # # #     if sday<prices[i]:
        # # #         sday=prices[i]
        # # #         maxpro=max(maxpro,sday-bday)
        # # #     elif bday>prices[i]:
        # # #         bday=prices[i]
        # # #         sday=prices[i]
        # # # return maxpro
                
        