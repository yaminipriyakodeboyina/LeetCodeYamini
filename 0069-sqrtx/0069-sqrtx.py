class Solution:
    def mySqrt(self, x: int) -> int:


        '''
        highest bound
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


        # left = 0
        # right = x

        # while left < right:
        #     mid = (left + right)//2

        #     if mid*mid >= x:
        #         right = mid
        #     else:
        #         left = mid+1
        # return left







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