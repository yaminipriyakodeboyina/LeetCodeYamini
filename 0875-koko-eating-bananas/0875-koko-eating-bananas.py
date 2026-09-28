class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:


        '''
        n piles

        h hours

        k banans per hr

        F   F   T   T   T   

        left = 1
        right = max(piles)

        while ;eft < right:
            mid

            if caneat(mid):
                right = mid
            else:
                left = mid+1
        return left

        '''

        def canEat(k):

            total = 0
            for pile in piles:
                total += pile//k
                if pile%k != 0:
                    total+=1
            return total <= h

        left = 1
        right = max(piles)


        while left < right:
            mid = (left+right)//2

            if canEat(mid):
                right = mid
            else:
                left = mid+1
        return left

        
















        
        
        '''
        2,3,4,5,6

        h hours

        speed banans/hour k

        minimum integer k, h hours

        piles , h

        max(piles) maximum koko can eat in one hour len(n)
        minimin min(piles), 

        search min(piles)/h to max(piles)/h
        value k   koko within h hours

        pies[] can be null, can h be negetive < edge cases
        binarysearch and find the minimum inetrger
        mid if we can finsh in h hours
            right = mid
        else:   
            left = mid+1
        return left

        h = 0
        i =0
        iterate through all the piles
            if we can complete pile < k:
                h+=1
            perfect multiple
                h += pilw[i]//k
            else:
                h = h+ pilw[i]//k+1
                
            h+=1

        return hours taken  < hours
        n = max(piles)
        log(n)*m
        '''

        left = 1
        right = max(piles)

        def canComplete(mid):
            i = 0
            hours_taken = 0

            while i < len(piles):

                hours_taken +=  piles[i]//mid
                if piles[i] % mid != 0:
                    hours_taken +=1
                i+=1
            return hours_taken <= h




        while left < right:
            mid = (left+right)//2

            if canComplete(mid):
                right  = mid
            else:
                left = mid+1
        return left
            

        ''' 3+2 = 5
        1,2,3,4.  h = 8. 
        left        right           mid             cancomplete
        1           10              7               True
        1           7               5               True
        1           5               
        '''



        