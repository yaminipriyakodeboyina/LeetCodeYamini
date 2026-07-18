class Solution:
    def getMoneyAmount(self, n: int) -> int:

        '''
        n = 1

        1

        cost = 0


        1,2

        1

        dp(1,n)

        1,n
        k

        k+ max(dp(1,k-1),dp(k+1, n))

        min_val
        @cache
        def getMinVal(left, right)
        left >= right:
            return 0

        iterate through left, right
            min_val = k+ max(dp(1,k-1),dp(k+1, n))
        return min_val

        without Memo
        T(n) = T(k) +T(n-1-k)
        tc 3^n
        SC o(n)

        with memo
        TC O(n^3)
        SC O(n^2)

        '''

        @cache
        def dp(left, right):
            if left >= right:
                return 0
            min_val = float("inf")
            for k in range(left,right+1):
                total = k + max(dp(left,k-1), dp(k+1, right))
                min_val = min(total, min_val)
            return min_val


        return dp(1,n)

        '''
        n= 3

        dp(1,3)

            k - 1,2,3

            k = 1
                dp(1,0) = 0
                1
                dp(2,3) = 2,3
                      k=2  dp(2,1) = 0
                            2
                            dp(3,3) = 0
                        retsult = 2
                0+2+1 = 3

                    k= 3
                            dp(2,2)
                            3
                            dp(4,3)
                0+1+3 = 4

            k = 2
                dp(1,1)
                2
                dp(3,3)
            result = 2


            k = 3
            dp(1,2) = k = 1 dp(1,0) +1+dp(2,2) = 1
                    k = 2 dp(1,1)+2+dp(3,2) = 2
            3
            dp(4,3) = 0
            4


        2
        '''     
        
        