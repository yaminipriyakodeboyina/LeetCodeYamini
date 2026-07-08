class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        '''
        dp[][]
        x t
        y= s
        TC O(m*n)
        SC O(m*n)


        abckkk
        kakckckk

            0   g   a   g   b   g                   g   c   c   g
        0   0   0   0   0   0   0                   0   0   0   0
        k   0   0   0   0   0   0                   0   0   0   0 
        k   0   0   0   0   0   0                   0   0   0   0   
        a   0   0   1   1   1   1                       1   1   1   1
        k   0   0   1   1   1   1                   1   1   1   1
        b   0   0   1   1   3   3
        



        
        # '''
        
        slength = len(s) + 1
        tlength = len(t) + 1

        dp = [[0]*slength for _ in range(tlength)]
        for j in range(slength):
            dp[0][j] = 1
        for i in range(1, tlength):
            for j in range(1, slength):
                if t[i-1] == s[j-1]:
                    # take s[i-1] or not
                    dp[i][j] = dp[i][j-1] + dp[i-1][j-1]
                else:
                    dp[i][j] = dp[i][j-1]
        return dp[tlength-1][slength-1]


        # slength = len(s) + 1
        # tlength = len(t) + 1

        # dp = [0]*tlength
        # dp[0] = 1
    
        # for i in range(1, slength):
        #     prev = 1
        #     for j in range(1,tlength):
        #         temp = dp[j]
        #         if s[i-1] == t[j-1]:
        #             dp[j] = prev+dp[j]
        #         prev = temp
        # return dp[len(t)]




        # #     for j in range(1, slength):
        # #         if t[i-1] == s[j-1]:
        # #             # take s[i-1] or not
        # #             dp[i][j] = dp[i][j-1] + dp[i-1][j-1]
        # #         else:
        # #             dp[i][j] = dp[i][j-1]
        # # return dp[tlength-1][slength-1]

        

        