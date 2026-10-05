class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:



        '''
        kakbkc
        abc
        i-1,j
        i.j-1
            0   k   a   k   b   k   c
        0   0   0   0   0   0   0   0

        a   0   0   1   1   1   1   1   

        b   0   0   1   1   2   2   2

        c   0   0   1   1   2   2   3


        dp(i,j): max no of subsequence see sofar from i,j to (m,n)


        def dp(i,j):
            if i == n or j==m:
                return 0
            
            result = 0

            if s[i] == t[j]:
                return dp(i+1,j+1)
            
            result = max(dp(i+1,j), dp(i,j+1))
            res

        '''


        @cache
        def dp(i,j):

            if i ==n or j == m:
                return 0
            
            if text1[i] == text2[j]:
                return 1+dp(i+1, j+1)

            return max(dp(i+1,j), dp(i,j+1))


        n = len(text1)
        m = len(text2)

        return dp(0,0)

















        '''
        kakbkc
        abc

        k a k
        ""
        k a 
        a

        k   a   k   b   k
        a

        k   a   k   b
        a b
            k   a   k   b   k   c
        0   0   0   0   0   0   0
    a   0   0   1   1   1   1   1  
    b   0   0   1   1   2   2   2
    c   0   0   1   1   2   2   3


        dp[i,j]  common subsequende

        def dp

        create m+1*n+1 matrix


        '''

        # m = len(text1)
        # n = len(text2)
        # dp = [[0 for _ in range(n+1)] for _ in range(m+1)]

        # for i in range(1,m+1):
        #     for j in range(1,n+1):
        #         if text1[i-1]  == text2[j-1]:
        #             dp[i][j] = dp[i-1][j-1]+1
        #         else:
        #             dp[i][j] = max(dp[i-1][j],dp[i][j-1])
        # return dp[m][n]



        # m = len(text1)
        # n = len(text2)
        # dp = [0 for _ in range(n+1)]
        
        # for i in range(1,m+1):
        #     tmp = dp[0]
        #     for j in range(1,n+1):
        #         if text1[i-1]  == text2[j-1]:
        #             prev = tmp
        #             tmp = dp[j]
        #             dp[j] = prev+1
        #         else:
        #             tmp = dp[j]
        #             dp[j] = max(dp[j],dp[j-1])
        # return dp[n]





























        # '''
        # text1 - abcdefg
        # text2 -  xjhanbvc

        # kdkekf

        #     0   a   b   c   d   e   f   g   
        # 0   0   0   0   0   0   0   0   0 
        # k   0   0   0   0   0   0   0   0
        # d   0   0   0   0   1   1   1   1
        # k   0   0   0   0   1   1   1   1
        # e   0   0   0   0   1   2   2   2
        # k   0   0   0   0   0   2   2   2
        # f   0   0   0   0   0   2   3   3
        # '''
        # m = len(text1)
        # n = len(text2)
        # dp = [[0]*(n+1) for _ in range(m+1)]
        # for i in range(1,m+1):
        #     for j in range(1,n+1):
        #         if text1[i-1] == text2[j-1]:
        #             dp[i][j] = dp[i-1][j-1]+1
        #         else:
        #             dp[i][j] = max(dp[i-1][j], dp[i][j-1])
        # return dp[m][n]

        # '''
        # dp(i,j) gives max length of subsequence so far
        # '''



        





        # # length1 = len(text1)+1
        # # length2 = len(text2)+1

        # # grid = [[0]* length2 for _ in range(length1)]

        # # for i in range(1,length1):
        # #     for j in range(1,length2):
        # #         if text1[i-1] == text2[j-1]:
        # #             grid[i][j] =  grid[i-1][j-1] + 1
        # #         else:
        # #             grid[i][j] = max(grid[i-1][j], grid[i][j-1])


        # # i = len(text1)
        # # j = len(text2)
        
        # # result = []
        # # while i > 0 and j > 0:
        # #     if text1[i-1] == text2[j-1]:
        # #         result.append(text1[i-1])
        # #         i-=1
        # #         j-=1
        # #     elif grid[i-1][j] > grid[i][j-1]:
        # #         i-=1
        # #     else:
        # #         j-=1

        # # print("".join(result[::-1]))
        # # return grid[length1-1][length2-1]

        # # # if len(text1) < len(text2):
        # # #     text2, text1 = text1, text2
        # # # length1 = len(text1)+1
        # # # length2 = len(text2)+1
        # # # dp = [0] * length2
        # # # result = []
        # # # for i in range(1,length1):
        # # #     prev = 0
        # # #     for j in range(1,length2):
        # # #         temp = dp[j]
        # # #         if text1[i-1] == text2[j-1]:
        # # #             dp[j] = prev + 1
        # # #             result.append(text1[i-1])
        # # #         else:
        # # #             dp[j] = max(dp[j], dp[j-1])
        # # #         prev = temp
        # # # print("".join(result))
        # # # return dp[length2-1]
        # # m = len(text1)
        # # n = len(text2)

        # # dp = [[0] * (n + 1) for _ in range(m + 1)]

        # # for i in range(1, m + 1):
        # #     for j in range(1, n + 1):
        # #         if text1[i - 1] == text2[j - 1]:
        # #             dp[i][j] = dp[i - 1][j - 1] + 1
        # #         else:
        # #             dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

        # # return dp[m][n]


        # # prev = [0] * (n + 1)

        # # for i in range(1, m + 1):
        # #     curr = [0] * (n + 1)

        # #     for j in range(1, n + 1):
        # #         if text1[i - 1] == text2[j - 1]:
        # #             curr[j] = prev[j - 1] + 1
        # #         else:
        # #             curr[j] = max(prev[j], curr[j - 1])

        # #     prev = curr

        # # return prev[n]
        # '''
        # abcde
        # ace
        # '''
        # @cache
        # def dp(i,j):
            
        #     if i == m or j == n:
        #         return 0

        #     if text1[i] == text2[j]:
        #         return 1+dp(i+1, j+1)
        #     else:
        #         return max(dp(i+1,j), dp(i, j+1))


        # m = len(text1)
        # n = len(text2)
        # return dp(0,0)
