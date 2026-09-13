class Solution:
    def minCost(self, n: int, cuts: List[int]) -> int:


        '''
        0   1   2   3   4   5   6
        dp(left, right) min cost to cut the ruler left right inclusive

        def dp(left, right):
            if left+1 == right:
                return 0
                result = float("inf")
            iterate over the cuts: (left+1, right)
            cost = right-left + dp(0,k)+dp(k,right)
            resturn result if result != -inf or 0

        dp(0,n)
        '''
        @cache
        def dp(left, right):
            if left+1 == right:
                return 0

            result = float("inf")
            for cut in cuts:
                if left < cut < right:
                    cost = right-left + dp(left,cut)+dp(cut,right)

                    result = min(result, cost)

            return result if result != float("inf") else 0

        return dp(0,n)
            







#         '''
#         n cuts

#         dp(0, n)
#         k 

#         dp(0,k)+(right-left)+dp(k,right)

#         n = 1
#         cuts=[]

#         dp(0,1)

#         n = 4
#         [2,3]

#         0,1,2,3,4

#         dp(0,2) + 4 + dp(2,4)
#         0 + 4 + dp(2,3)+ 2+ dp(3,4)
#         0+4+0+2+0 = 6

#         0,1,2,3,4
#         dp(0,3) +4+dp(3,4) - 3
#         dp(0,2) + 3+dp(2,3) + 4+0 -4
#         0+3+0+4+0 = 7


#         base left+1 = right
#         return 0
#         min_val = float("inf")
#         for k in cuts:
#             cal min_val for all the cuts
#         return min_val

        
#         '''

#         @cache
#         def dp(left, right): # 0,2

#             if left+1 == right: # 
#                 return 0
#             min_val = float("inf")
#             for k in cuts: # 1,2
#                 if left <k <right:

#                     total = dp(left,k)
#                     total += right-left
#                     total += dp(k,right)

#                     min_val = min(min_val, total)

#             return 0 if min_val == float("inf") else min_val

#         return dp(0,n)

#         '''
#          n = 7, cuts = [1,3,4,5] → 16
#          0,1,2,3,4,5,6,7

#          dp(0,7)
#             cut 1
#                 dp(0,1) = 0
#                 7
#                 d(1,7) dp(1,3) = 0
#                         6
#                         dp(3,7) 
#                               7  dp(3,4)
#                                 4
#                                 dp(4,7) 
#                                          3   dp(4,5)
#                                             3
#                                             dp(5,7)
#             7+6+7 = 20






#         n = 4, cuts = [1,2]     → 6
#         0,1,2,3,4
#         [1,2]

#         dp(0,4)
#             1 cut      dp(0,1) - 0
#                         4
#                         dp(1,4) =3= - dp(1,2)  - 0
#                                     3
#                                 dp(2,4) - 0

#             0+4+3 = 7

#             2 cut
#                     dp(0,2) = 2 = dp(0,1) 2 dp(1,2)
#                     4
#                     dp(2,4) = 0

#             2+4+0 = 6



#         n = 4, cuts = [2]       → 4
#         0,1,2,3,4

#         dp(0,4)  
#            = dp(0, 2) - 0
#             + 4
#             + dp(2,4)  - 0
#             = 4





#         n = 2, cuts = [1]       → 2

#         0,1,2
#         dp(0,2)
#         - 1 as cut
#                 dp(0,1) - 0
#                 2
#                 dp(1,2) - 0
#                 = 2

#         n = 4, cuts = [2]       → 4


#         n = 4, cuts = [1,2]     → 6
#         n = 7, cuts = [1,3,4,5] → 16




















#         n = 2 cuts []

#         0,1,2

#         dp(0,2).  - return 0

#         n= 4   cuts = [2,3]

#         dp(0,4)

#         - 2 cut 
#             dp(0,2) - 0
#             4
#             dp(2,4) = 2 = dp(2,3) = 0 <- 3 cut
#                         2
#                     dp(3,4) - 0
#             0+4+2 = 6


#         - 3 cut

#             dp(0,3)=3= - dp(0,2)  - 0
#                         3
#                       dp(2,3) - 0
#             4
#             dp(3,4)  -0


#         3+0+4 = 7




#                 n = 2, cuts = [1]       → 2
#         n = 4, cuts = [2]       → 4
#         n = 4, cuts = [1,2]     → 6
#         n = 7, cuts = [1,3,4,5] → 16
#         '''

































# #         '''
# #         (0, n)
# #         length cuts
        
# #         0, k, n

# #         0,k and k,n

# #         left+1 = right
# #         return 0

# #         Bactracking

# #         eg

# #         1
# #         []. cost - 0

# #         0,1,2,3

# #         [1]

# #         0,1 1,2,3
# #         1       2 = 3


# #         0,1,2,3

# #         1,2

# #         0,1     1,2,3
# #         1       2
# #                 1,2 2,3
# #                 1      1

# #         cost = 1+2+1+1 = 5

# #         0,1,2,3

# #         0,1,2       2,3
# #         2           1
# #         1 1
# #         2+1+1+1 = 5


# #         0,1,2,3,4

# #         1,2

# #         0,1     1,2,3,4
# #         1       3
# #                 1,2 2,3,4
# #                 1      2

# #         cost = 1+3+1+2 = 7

# #         0,1,2,3,4

# #         0,1,2       2,3,4
# #         2           2
# #         1 1
# #         2+2+1+1 = 6


# #         (left, right)

# #         k
# #         def backtracking(left,right)
# #         base case completing all the cuts
# #         return 0

# #         for each cut in tyhe cuts:
# #             if not used
# #                 visited to True
# #                 bactracking(left,k)
# #                 total = k-left +right-k
# #                 backtracking to false

# #                 min_val = 
# #         return min_val

# #         T(n) = T(k)+ T(n-k-1)
# #         3^n
# #         O(n)

# #         n^2*len(cuts)
# #         O(n^2)


# #         '''
# #         @cache
# #         def backtracking(left, right):

# #             if left+1 == right:
# #                 return 0
# #             min_val = float("inf")
# #             for k in cuts:
# #                 if left < k <right:
# #                     total = 0
# #                     total = backtracking(left, k)
# #                     total += k-left + right-k
# #                     total += backtracking(k, right)
# #                     min_val = min(min_val, total)
# #             return 0 if min_val == float("inf") else min_val

# #         return backtracking(0,n)

# #         '''
# #         0,1,2,3,4

# #         1,2

# #         backtracking(0,4)

# #  backtracking(0,1) 0             backtracking(0,2)           
# #  1+3                                2+2
# #   backtracking(1,4)             backtracking(2,4)  

# #      backtracking(1,2) 0            backtracking(0,1) backtracking(1,2) 1+1 =2    
# #      1+2 =3
# #        backtracking(2,4) 0          backtracking(2,4) 0
# # 6
        
# #         visited     total
# #         1           0

# #         1
# #         []. cost - 0

# #         visited     total



# #         backtracking(0,1)




# #         '''
        