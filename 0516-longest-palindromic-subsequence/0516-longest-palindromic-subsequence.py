class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:

        # n = len(s)

        # # @cache
        # # def dfs(i,j):
        # #     if i == j:
        # #         return 1
        # #     elif i > j:
        # #         return 0

        # #     if s[i] == s[j]:
        # #         return dfs(i+1,j-1) + 2
        # #     return max(dfs(i+1,j), dfs(i,j-1))



        # # return dfs(0,n-1)

        # dp = [[0]* n for _ in range(n)]

        # for i in range(n-1, -1, -1):
        #     dp[i][i] = 1
        #     for j in range(i+1, n):
        #         if s[i] == s[j]:
        #             dp[i][j] = dp[i+1][j-1]+2
        #         else:
        #             dp[i][j] = max(dp[i+1][j],dp[i][j-1])
        # return dp[0][n-1]


        '''
        bactracking
        '''
        @cache
        def backtracking(i,j):
            if i == j:
                return 1
            elif i> j:
                return 0
            if s[i] == s[j]:
                return backtracking(i+1, j-1) + 2
            return max(backtracking(i,j-1), backtracking(i+1,j))

        n = len(s)
        return backtracking(0, n-1)