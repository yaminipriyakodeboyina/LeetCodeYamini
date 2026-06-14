class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        # length1 = len(text1)+1
        # length2 = len(text2)+1

        # grid = [[0]* length2 for _ in range(length1)]

        # for i in range(1,length1):
        #     for j in range(1,length2):
        #         if text1[i-1] == text2[j-1]:
        #             grid[i][j] =  grid[i-1][j-1] + 1
        #         else:
        #             grid[i][j] = max(grid[i-1][j], grid[i][j-1])
        # return grid[length1-1][length2-1]

        if len(text1) < len(text2):
            text2, text1 = text1, text2
        length1 = len(text1)+1
        length2 = len(text2)+1
        dp = [0] * length2

        for i in range(1,length1):
            prev = 0
            for j in range(1,length2):
                temp = dp[j]
                if text1[i-1] == text2[j-1]:
                    dp[j] = prev + 1
                else:
                    dp[j] = max(dp[j], dp[j-1])
                prev = temp
        return dp[length2-1]
        