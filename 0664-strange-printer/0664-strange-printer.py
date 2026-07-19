class Solution:
    def strangePrinter(self, s: str) -> int:
        
        '''
        aaaaaabffffbeeecc

        ant
        ant
        n = len(s)
        dp(0,n-1)
        dp(0, n-1)
        k
        1+dp(1,k-1)+dp(k+1,n-1)
        aant
        aant
        3
        ante- 4
        anate
        anate - 4
        p = s.copy()

        dp(0,n-1)
        ietrate over left+1,right as ending
            dp(left+1,k)+dp(k+1,right)



        '''

        @cache
        def dp(left,right):
            if left > right:
                return 0
            
            if left == right:
                return 1

            result = 1 + dp(left+1,right)

            for k in range(left+1, right+1):
                if s[k] == s[left]:
                    result = min(result, dp(left,k-1)+dp(k+1,right))
            return result
        n = len(s)
        return dp(0,n-1)
        