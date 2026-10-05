class Solution:
    def numDistinct(self, s: str, t: str) -> int:


        '''
        rabbbit
        rabbit

        dp(i,j). max

        '''
        @cache
        def dp(i,j):
            if j == n:
                return 1
            elif i == m:
                return 0
            
            count = 0

            if s[i] == t[j]:
                count += dp(i+1,j+1)

            count += dp(i+1,j)
            return count



        m = len(s)
        n = len(t)

        return dp(0,0)


#         '''
#         kakakbkc
#         abc
#         abc

#         dp(i,j) 

#         i==len(s) or j == len(t):
#             return 0
        
#         if s[i] == t[j]:
#             (dp(i+1,j+1)+dp(i+1,j))


#         Time complexity O(n^m)
#         Space complexity O(n^n)
#         stacj O(m+n)

#         '''

#         @cache
#         def dp(i,j):
#             if j == n:
#                 return 1

#             if i == m:
#                 return 0
            
#             if s[i] == t[j]:
#                 return dp(i+1, j+1) + dp(i+1, j)
#             else:
#                 return dp(i+1,j)



#         m = len(s)
#         n  = len(t)
#         return dp(0,0)

# #         '''

# #         dp(i,j)

# #         if i == len(s) or j == len(t):
# #             return 0
# #         count = 0
# #         for i in range(len(s)):
# #             if s[i] == t[j]
# #                 count += 1 * dp(i+1, j)
# #             else:

# #         else:

        
# #         t - abc
# #         s - aabc

# #         '''



# #         '''
# #         abdc
# #         abd- 1

# #         abddc
# #          22
# #         abdc
# #         abdc
# #         dp(i,j). give s no of dist subsequenses s[i:] t[j:]
# #         take it 
# #         dp(i+1,j+1)

# #         dp(i+1,j)

# #         add them 
# #         return result
# #         ""
# #         a

# #         if j is exhasted, return 1
# #         if i exhausted j is not exhausted return 0
# #         rsult = 0
# #         take it  
# #         s[i] == t[j]
# #             result += dp(i+1,j+1)

# #         result += dp(i+1,j)

# #         abddc
# #         abd

# #         '''

# #         @cache
# #         def dp(i,j):

# #             if len(t) == j:
# #                 return 1

# #             if len(s) == i:
# #                 return 0

# #             result = 0

# #             if s[i] == t[j]:
# #                 result += dp(i+1,j+1)

# #             result += dp(i+1,j)

# #             return result

# #         return dp(0,0)

# #         '''
# #         s ""
# #         t a
# #         return 0

# #         s abddc
# #         t adc

        

# #                 dp(0,0) 2
# #     dp(1,1) 2         dp(1,0) return 0

# #    dp(2,1) 1+1 = 2

# # dp(3,2) 1     dp(3,1)1

# # dp(4,2)

# # ans = 2

# #         '''








# # #         '''
# # #         dp[][]
# # #         x t
# # #         y= s
# # #         TC O(m*n)
# # #         SC O(m*n)


# # #         abckkk
# # #         kakckckk

# # #             0   g   a   g   b   g                   g   c   c   g
# # #         0   1   1   1   1   1   1                   0   0   0   0
# # #         k   0   0   0   0   0   0                   0   0   0   0 
# # #         k   0   0   0   0   0   0                   0   0   0   0   
# # #         a   0   0   1   1   1   1                       1   1   1   1
# # #         k   0   0   1   1   1   1                   1   1   1   1
# # #         b   0   0   1   1   3   3
        



        
# # #         # '''
        
# # #         slength = len(s) + 1
# # #         tlength = len(t) + 1

# # #         dp = [[0]*slength for _ in range(tlength)]
# # #         for j in range(slength):
# # #             dp[0][j] = 1
# # #         for i in range(1, tlength):
# # #             for j in range(1, slength):
# # #                 if t[i-1] == s[j-1]:
# # #                     # take s[i-1] or not
# # #                     dp[i][j] = dp[i][j-1] + dp[i-1][j-1]
# # #                 else:
# # #                     dp[i][j] = dp[i][j-1]
# # #         return dp[tlength-1][slength-1]


# # #         # slength = len(s) + 1
# # #         # tlength = len(t) + 1

# # #         # dp = [0]*tlength
# # #         # dp[0] = 1
    
# # #         # for i in range(1, slength):
# # #         #     prev = 1
# # #         #     for j in range(1,tlength):
# # #         #         temp = dp[j]
# # #         #         if s[i-1] == t[j-1]:
# # #         #             dp[j] = prev+dp[j]
# # #         #         prev = temp
# # #         # return dp[len(t)]




# # #         # #     for j in range(1, slength):
# # #         # #         if t[i-1] == s[j-1]:
# # #         # #             # take s[i-1] or not
# # #         # #             dp[i][j] = dp[i][j-1] + dp[i-1][j-1]
# # #         # #         else:
# # #         # #             dp[i][j] = dp[i][j-1]
# # #         # # return dp[tlength-1][slength-1]




# # #         #  backtracking
# # #         # from functools import cache

# # # # class Solution:
# # # #     def numDistinct(self, s: str, t: str) -> int:

# # # #         @cache
# # # #         def dfs(i, j):
# # # #             # formed all of t
# # # #             if j == len(t):
# # # #                 return 1

# # # #             # exhausted s but still need chars from t
# # # #             if i == len(s):
# # # #                 return 0

# # # #             # option 1: skip s[i]
# # # #             ways = dfs(i + 1, j)

# # # #             # option 2: use s[i], only if it matches t[j]
# # # #             if s[i] == t[j]:
# # # #                 ways += dfs(i + 1, j + 1)

# # # #             return ways

# # # #         return dfs(0, 0)
        

        