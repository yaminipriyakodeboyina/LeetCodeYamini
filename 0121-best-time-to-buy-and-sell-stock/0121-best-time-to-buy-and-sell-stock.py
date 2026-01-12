class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buyDay = prices[0]
        sellDay = prices[0]
        maxProfit = 0
        for i in range(0, len(prices)):
            if sellDay < prices[i]:
                sellDay = prices[i]
                maxProfit = max(maxProfit, sellDay - buyDay)
            elif buyDay > prices[i]:
                buyDay = prices[i]
                sellDay = prices[i]
        return maxProfit




        # bday=prices[0]
        # sday=prices[0]
        # maxpro=0
        # for i in range(1,len(prices)):
        #     if sday<prices[i]:
        #         sday=prices[i]
        #         maxpro=max(maxpro,sday-bday)
        #     elif bday>prices[i]:
        #         bday=prices[i]
        #         sday=prices[i]
        # return maxpro
                
        