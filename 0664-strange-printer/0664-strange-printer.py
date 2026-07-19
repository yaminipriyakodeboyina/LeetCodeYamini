class Solution:
    def strangePrinter(self, s: str) -> int:

        '''

        abc - 3

        aba
        aaa
        aba - 2 times

        "a" - 1 time

        dp(0,n-1) 
        @cache
        dp(left, right)
        we need start with 0,n-w
            if left > right:
                return 0
            if left == right:
                return 1
            best = 1+dp(left+,right)

            for k in range(left+1, right+1):
                if s[left] == s[k]:
                    compare best with dp(left, k-1)+dp(k+1, right)
            return min_val

        Time complexity O(n^3)
        Space complexity O(n^2)

        '''
        @cache
        def dp(left, right):
            if left > right:
                return 0

            if left == right:
                return 1
            best = 1+ dp(left+1,right)
            for k in range(left+1, right+1):
                if s[left] == s[k]:
                    best = min(best, dp(left,k-1)+dp(k+1, right))
            return best
        n= len(s)
        return dp(0,n-1)



        





        
#         '''
#         aaaaaabffffbeeecc

#         ant
#         ant
#         n = len(s)
#         dp(0,n-1)
#         dp(0, n-1)
#         k
#         1+dp(1,k-1)+dp(k+1,n-1)
#         aant
#         aant
#         3
#         ante- 4
#         anate
#         anate - 4
#         p = s.copy()

#         dp(0,n-1)
#         ietrate over left+1,right as ending
#             dp(left+1,k)+dp(k+1,right)



#         '''

#         @cache
#         def dp(left,right):
#             if left > right:
#                 return 0
            
#             if left == right:
#                 return 1

#             result = 1 + dp(left+1,right)

#             for k in range(left+1, right+1):
#                 if s[k] == s[left]:
#                     result = min(result, dp(left,k-1)+dp(k+1,right))
#             return result
#         n = len(s)
#         return dp(0,n-1)


#         '''
#         "" - 0

#         "a" - 1

#         "aba"
#                 dp(0,2)
# 1+dp(1,2)   dp(0,1)+dp(3,2)
# 1+1+dp(2,2)   1+1+0 = 2
# 1+1+1 = 3

# dp(0,2) = min(3,2) =2


#         '''
        