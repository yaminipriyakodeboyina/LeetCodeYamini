from functools import cache
class Solution:
    def minCut(self, s: str) -> int:
        '''
        aab

        aa b

        dp(i). s[i:]

        dp[i:j]

        is_pal[][] 

        backtracking dp(0)
        a
        aa
        cabac
        abc
        aabb

        min_cuts+=1

        TC O(n^2)
        SC O(n^2)
        '''

        n = len(s)
        is_pal = [[False]*n for _ in range(n)]

        for end in range(n):
            for start in range(end+1):
                if s[start] == s[end]:
                    if end-start <=2 or is_pal[start+1][end-1]:
                        is_pal[start][end] = True
        @cache
        def dp(i):

            if i == n:
                return -1
            result = float("inf")
            for j in range(i, n):
                if is_pal[i][j]:
                    result = min(result, 1+dp(j+1))
            return result
                
        return dp(0)


        
    #     '''
    #     dp(i) - min number of cuts

    #     base 
    #     i== len(s) return -1

    #     for k in range(i+1, len(s)):
    #         if_pal
    #         min(1+dp(k+1))

    #     return min


    #     aab

    #     a   ab      aa  b
    #     0 and 3
    #     1,2
    #     '''

        
    #     n = len(s)
    #     if n==0:
    #         return 0

    #     is_pal = [[False]*n for _ in range(n)]

        
    #     for end in range(n):
    #         for start in range(end+1):
    #             if s[start] == s[end]:
    #                 if end-start <= 2 or is_pal[start+1][end-1]:
    #                     is_pal[start][end] = True

    # '''
    # 0
    # 00

    # 1
    # 01
    # 11

    # 2
    # 02
    # 12
    # 22

    # 3
    # 03
    # 1
    # '''
        

    #     @cache  
    #     def dp(i):
    #         if i == n:
    #             return -1

    #         result = float("inf")
    #         for j in range(i,n):
    #             if is_pal[i][j]:
    #                 result = min(result, 1+dp(j+1))
    #         return result

        
    #     return dp(0)




        

            

        














    # #     def is_pal():
    # #         n= len(s)
    # #         pal = [[False]*n for _ in range(n)]
    # #         for end in range(n):
    # #             for start in range(end+1):
    # #                 if s[start] == s[end]:
    # #                     if end-start <=2 or pal[start+1][end-1]:
    # #                         pal[start][end] = True
    # #         return pal

    # #     @cache
    # #     def backtracking(i):

    # #         if i >= len(s)-1:
    # #             return 0
    # #         result = float("inf")
    # #         for j in range(i, len(s)):
    # #             if pal[i][j]:
    # #                 if j==len(s)-1:
    # #                     result = min(result,0)
    # #                 else:
    # #                     result = min(backtracking(j+1)+1, result)
    # #         return result
        
    # #     pal = is_pal()
    # #     return backtracking(0)

    # #     '''
        
    # #             aab

    # #     a|ab    aa|b       aab  

    # # a|a|b                   





    # #     '''


    # #     def backtracking(i):
    # #         nonlocal result, cuts
    # #         if i == len(s):
    # #             result = min(result, cuts)
    # #             return

    # #         for j in range(i, len(s)):
    # #             if s[i:j+1] == s[i:j+1:-1]:
    # #                 cuts+=1
    # #                 backtracking(j+1)
    # #                 cuts-=1

    # #     cuts= 0
    # #     result = float("inf")
    # #     backtracking(0)
    # #     return result-1













    # # #    '''
    # # #     n = len(s)
    # # #     # palindrome[i][j] = True if s[i:j+1] is palindrome
    # # #     palindrome = [[False] * n for _ in range(n)]

    # # #     for end in range(n):
    # # #         for start in range(end + 1):
    # # #             if s[start] == s[end] and (end - start <= 2 or palindrome[start + 1][end - 1]):
    # # #                 palindrome[start][end] = True

    # # #     # dp[i] = minimum cuts needed for s[0:i+1]
    # # #     dp = [0] * n

    # # #     for end in range(n):
    # # #         if palindrome[0][end]:
    # # #             dp[end] = 0
    # # #         else:
    # # #             dp[end] = end
    # # #             for start in range(1, end + 1):
    # # #                 if palindrome[start][end]:
    # # #                     dp[end] = min(dp[end], dp[start - 1] + 1)

    # # #     return dp[n - 1]
    # # #    '''

    # # #     n = len(s)

    # # #     palindrome = [[False]*n for _ in range(n)]

    # # #     for end in range(n):
    # # #         for start in range(end+1):
    # # #             if s[start] == s[end] and end-start <= 2 or palindrome[start+1][end-1]:
    # # #                 palindrome[start][end] = True

    # # #     dp = [0]*n

    # # #     while end in range(n):
    # # #         if palindrome[0][end]:
    # # #             dp[end] = 0
    # # #         else:
    # # #             for start in range(1, end+1):
    # # #                 if palindrome[start][end]:
    # # #                     dp[end] = min(dp[end], dp[start - 1] + 1)
    # # #     return dp[n-1]



        
                    




    