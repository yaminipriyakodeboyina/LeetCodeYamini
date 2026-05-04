class Solution:
    def mySqrt(self, x: int) -> int:


        '''
        lowest bound
        '''
        left = 0
        right = x

        while left < right:
            mid = (left + right)//2+1

            if mid*mid > x:
                right = mid - 1
            else:
                left = mid
        return right







        # l = 0
        # r = x
        # while l <= r:
        #     mid = (l+r)//2
        #     midS = mid*mid
        #     if midS == x:
        #         return mid
        #     elif midS < x:
        #         l = mid + 1
        #     else:
        #         r = mid - 1
        # return r