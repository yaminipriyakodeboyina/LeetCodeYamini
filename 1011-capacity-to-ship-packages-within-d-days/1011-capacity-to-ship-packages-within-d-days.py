class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:




        '''
        days

        left = max(weights)

        right = sum(weights)

        '''
        def canShip(k):
            i = 0
            n = len(weights)
            total = 0
            day_needed = 1
            while i< n:
                total += weights[i]
                if total > k:
                    total = weights[i]
                    day_needed+=1
                i+=1
            return day_needed <= days

        left = max(weights)
        right = sum(weights)

        while left < right:
            mid = (left+right)//2

            if canShip(mid):
                right = mid
            else:
                left = mid + 1
        return left





        # '''
        # search space
        # left = max(weight)
        # right = sum(weight)
        # weight capacilty


        # canComplete:
        #     iterate over weight:
        #       days_needed = weight//mid
        #       if weight %mid != 0:
        #         days_needed +=1
        #     return days_needed < days


        # left = max(weight)
        # right = sum(weight)

        # caCompelte:
        #     mid = right
        # else
        #     left = mid+1
        # return left


        # days
        # weights
        # '''
        