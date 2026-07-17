class Solution:
    def getMoneyAmount(self, n: int) -> int:


        '''
        dp(1,n)

        min_val = k+ max(dp(1,k-1), dp(k+1,n))

        1, 2

        dp(1,0) +1 dp(2,2)
        left >= right:
        return 0
        T(n) = T(k)+ T(n-k-1)
        3^n
        O(n)

        n^3
        n^2
        '''
        @cache
        def dp(left, right):
            if left >= right:
                return 0
            min_val = float("inf")
            for k in range(left, right+1):
                total = k + max(dp(left, k-1), dp(k+1, right))
                min_val = min(total, min_val)
            return min_val
        return dp(1,n)

        '''
        1 
        dp(1,1)

        1,2
        dp(1,2) # 1
        dp(1,0)+1+dp(2,2)
        0+1+0 =1

        dp(1,1)+2+dp(3,2)= 0+2+0 = 2


        1,2,3

        dp(1,0)+1+dp(2,3)
                    dp(2,1) +. 2+dp(3,3)

        3
        '''


        




        # '''
        # 1, ... n
        # x

        # if left+1 = right:
        #     return 0

        # dp(1, x) + x

        # dp(x,n) + x

        # min_val

        # dp(0,n)

        # dp(left,right)

        # dp(left,k)+k+dp(k,right)

        # dp
        # base 
        # left+1  == right
        #     return 0
        # iterate over k from left , right
        # min_val = dp(left, k)+k+left(k,right)

        # Time complexity
        # T(n) = T(k) + T(n-k-1)
        # without memo
        # TC 3^n
        #     SC O(n)

        # with memo
        # TC n^3
        # SC n^2
        # '''
        # @cache
        # def dp(left, right):

        #     if left >= right:
        #         return 0
        #     min_val = float("inf")
        #     for k in range(left, right+1):
        #         total = k + max(dp(left, k-1), dp(k+1, right))

        #         min_val = min(min_val, total)
            
        #     return min_val



        # return dp(1,n)

        # '''
        # 1

        # dp(1,1)
        #     left == right
        #         return 0
        
        # 1,2

        # dp(1,2)
        #         dp(1,1) - 0
        #         1
        #         dp(1,2) - 0

        #         dp(2,1)
        #         2
        #         dp(2,2)


        #         dp(0,1)
        #         1
        #         dp(1,3)
        #                 dp(1,2)
        #                 2
        #                 dp(2,3)

        #                 ``
        # 12
        # '''
        