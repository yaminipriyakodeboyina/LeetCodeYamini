class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:

        @cache
        def palindrome(left, right):
            if left == right:
                return 1
            if left > right:
                return 0

            if s[left] == s[right]:
                return 2 + palindrome(left+1, right-1)
            else:
                return max(palindrome(left+1, right), palindrome(left, right-1))


        return palindrome(0,len(s)-1)



        # def palidrome(i,j):
        #     if len(s) == i or len(s) == j:
        #         return 0

        #     if s[i] == s[j] or abs(i-j) <=2:
        #         return 1+ palindrome(i+1,j+1)
        #     else:


        # # n = len(s)

        # # # @cache
        # # # def dfs(i,j):
        # # #     if i == j:
        # # #         return 1
        # # #     elif i > j:
        # # #         return 0

        # # #     if s[i] == s[j]:
        # # #         return dfs(i+1,j-1) + 2
        # # #     return max(dfs(i+1,j), dfs(i,j-1))



        # # # return dfs(0,n-1)

        # # dp = [[0]* n for _ in range(n)]

        # # for i in range(n-1, -1, -1):
        # #     dp[i][i] = 1
        # #     for j in range(i+1, n):
        # #         if s[i] == s[j]:
        # #             dp[i][j] = dp[i+1][j-1]+2
        # #         else:
        # #             dp[i][j] = max(dp[i+1][j],dp[i][j-1])
        # # return dp[0][n-1]


        # # '''
        # # bactracking
        # # '''
        # # @cache
        # # def backtracking(i,j):
        # #     if i == j:
        # #         return 1
        # #     elif i> j:
        # #         return 0
        # #     if s[i] == s[j]:
        # #         return backtracking(i+1, j-1) + 2
        # #     return max(backtracking(i,j-1), backtracking(i+1,j))

        # # n = len(s)
        # # return backtracking(0, n-1)


        # '''
        # dp

        # for n-1
        # for j_1
        # ==
        # i+1,j+1 + 2
        # i+1,j i,j+1


        #     0   a   a   b   a

        # 0   0   0   0   0   0   

        # a   0   1   1   1   1

        # a   0   1   2   2   2

        # b   0   1   2   3   3

        # a   0   1   2   3   4
        # '''


        # n = len(s)
        # dp = [[0]*(n+1) for _ in range(n+1)]
        # dp[1][1] = 1
        # for i in range(1,n):
        #     for j in range(1,n):
        #         if s[i-1] == s[j-1]:
        #             dp[i][j] = dp[i-1][j-1]+2
        #         else:
        #             dp[i][j] = max(dp[i-1][j], dp[i][j-1])
        # return dp[n][n]



        # # n = len(s)
        # # dp = [[0]*(n) for _ in range(n)]

        # # for row in range(n-1,-1,-1):
        # #     dp[row][row] = 1
        # #     for col in range(row+1, n):
        # #         if s[row] == s[col]:
        # #             dp[row][col] = dp[row+1][col-1]+2
        # #         else:
        # #             dp[row][col] = max(dp[row+1][col],dp[row][col-1])
        # # return dp[0][n-1]

